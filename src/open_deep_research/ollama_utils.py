"""
Utility functions to handle structured output for models that don't support it natively,
specifically for Ollama models.
"""
import json
import re
import asyncio
from typing import Type, TypeVar, Any, Dict
from pydantic import BaseModel, ValidationError
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import HumanMessage, SystemMessage

T = TypeVar('T', bound=BaseModel)

class StructuredOutputWrapper:
    """Wrapper to add structured output capability to models that don't support it natively."""
    
    def __init__(self, model: BaseChatModel, schema: Type[T], max_retries: int = 3):
        self.model = model
        self.schema = schema
        self.max_retries = max_retries
        
    def _create_structured_prompt(self, original_prompt: str) -> str:
        """Create a prompt that requests structured JSON output."""
        schema_fields = []
        for field_name, field_info in self.schema.model_fields.items():
            field_type = field_info.annotation
            description = field_info.description or ""
            schema_fields.append(f'"{field_name}": {self._get_type_description(field_type)} // {description}')
        
        schema_str = "{\n  " + ",\n  ".join(schema_fields) + "\n}"
        
        structured_prompt = f"""
{original_prompt}

IMPORTANT: You must respond with valid JSON in exactly this format:
{schema_str}

Your response should contain ONLY the JSON object, no additional text before or after.
"""
        return structured_prompt
    
    def _get_type_description(self, field_type: Any) -> str:
        """Get a description of the expected type for the JSON schema."""
        if field_type == str:
            return '"string value"'
        elif field_type == int:
            return 'integer'
        elif field_type == float:
            return 'number'
        elif field_type == bool:
            return 'true/false'
        elif hasattr(field_type, '__origin__') and field_type.__origin__ == list:
            return '["array", "of", "values"]'
        else:
            return '"string value"'
    
    def _extract_json_from_response(self, response: str) -> Dict[str, Any]:
        """Extract JSON from the model response."""
        # Try to find JSON in the response
        json_pattern = r'\{.*\}'
        matches = re.findall(json_pattern, response, re.DOTALL)
        
        if matches:
            json_str = matches[0]
        else:
            # If no JSON found, try the whole response
            json_str = response.strip()
        
        try:
            return json.loads(json_str)
        except json.JSONDecodeError as e:
            # If JSON parsing fails, try to clean the response
            cleaned = self._clean_json_response(json_str)
            try:
                return json.loads(cleaned)
            except json.JSONDecodeError:
                raise ValueError(f"Could not parse JSON from response: {response}") from e
    
    def _clean_json_response(self, response: str) -> str:
        """Clean common issues in JSON responses."""
        # Remove markdown code blocks
        response = re.sub(r'```json\s*', '', response)
        response = re.sub(r'```\s*', '', response)
        
        # Remove leading/trailing whitespace
        response = response.strip()
        
        # Ensure it starts and ends with braces
        if not response.startswith('{'):
            start_idx = response.find('{')
            if start_idx != -1:
                response = response[start_idx:]
        
        if not response.endswith('}'):
            end_idx = response.rfind('}')
            if end_idx != -1:
                response = response[:end_idx + 1]
        
        return response
    
    async def ainvoke(self, messages, **kwargs):
        """Async invoke with structured output and retry logic."""
        last_exception = None
        
        for attempt in range(self.max_retries):
            try:
                # Modify the last message to include structured output instructions
                if messages and hasattr(messages[-1], 'content'):
                    original_content = messages[-1].content
                    structured_content = self._create_structured_prompt(original_content)
                    modified_messages = messages[:-1] + [HumanMessage(content=structured_content)]
                else:
                    modified_messages = messages
                
                # Get response from the model
                response = await self.model.ainvoke(modified_messages, **kwargs)
                response_text = response.content if hasattr(response, 'content') else str(response)
                
                # Parse the JSON response
                try:
                    json_data = self._extract_json_from_response(response_text)
                    return self.schema(**json_data)
                except (ValidationError, ValueError) as e:
                    if attempt == self.max_retries - 1:
                        # If this is the last attempt, create a fallback response
                        return self._create_fallback_response(response_text)
                    else:
                        last_exception = e
                        # Wait a bit before retrying
                        await asyncio.sleep(0.5)
                        continue
                        
            except Exception as e:
                last_exception = e
                if attempt == self.max_retries - 1:
                    # If this is the last attempt, create a fallback response
                    return self._create_fallback_response("")
                await asyncio.sleep(0.5)
                continue
        
        # This should not be reached, but just in case
        return self._create_fallback_response("")
    
    def _create_fallback_response(self, response_text: str) -> T:
        """Create a fallback response when JSON parsing fails."""
        # Try to extract meaningful information for common schema types
        if self.schema.__name__ == "ClarifyWithUser":
            # Check if response indicates clarification is needed
            needs_clarification = any(word in response_text.lower() 
                                    for word in ["clarify", "unclear", "need more", "specify", "question"])
            
            if needs_clarification:
                return self.schema(
                    need_clarification=True,
                    question="Could you please provide more details about your research topic?",
                    verification="I'll start the research once you provide the additional information."
                )
            else:
                return self.schema(
                    need_clarification=False,
                    question="",
                    verification="I'll start researching your topic now."
                )
        
        elif self.schema.__name__ == "ResearchQuestion":
            return self.schema(
                research_brief=response_text[:500]  # Truncate if too long
            )
        
        elif self.schema.__name__ == "ConductResearch":
            return self.schema(
                research_topic=response_text[:300]
            )
        
        # Generic fallback - try to map response to first string field
        for field_name, field_info in self.schema.model_fields.items():
            if field_info.annotation == str:
                return self.schema(**{field_name: response_text})
        
        # Last resort - use defaults
        return self.schema()

    def with_retry(self, stop_after_attempt: int = 3, **kwargs):
        """Create a new wrapper with retry configuration."""
        return StructuredOutputWrapper(self.model, self.schema, max_retries=stop_after_attempt)
    
    def with_config(self, config):
        """Create a new wrapper with updated model configuration."""
        new_model = self.model.with_config(config) if hasattr(self.model, 'with_config') else self.model
        return StructuredOutputWrapper(new_model, self.schema, max_retries=self.max_retries)


def create_structured_output_model(model: BaseChatModel, schema: Type[T]) -> StructuredOutputWrapper:
    """Create a structured output wrapper for models that don't support it natively."""
    return StructuredOutputWrapper(model, schema)


def is_ollama_model(model_name: str) -> bool:
    """Check if the model is an Ollama model."""
    return model_name.startswith("ollama:")


def get_structured_output_model(model: BaseChatModel, schema: Type[T], model_name: str = "") -> Any:
    """Get a model with structured output capability, using wrapper for Ollama models."""
    if is_ollama_model(model_name):
        return create_structured_output_model(model, schema)
    else:
        # Use native structured output for supported models
        return model.with_structured_output(schema)
