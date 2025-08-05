# Open Deep Research

Open Deep Research is a comprehensive, open-source research agent designed for automated deep research across multiple model providers, search tools, and deployment environments. The system supports both cloud-based and local model configurations, making it suitable for organizations requiring privacy-focused research workflows.

## Getting Started

### Prerequisites

- Python 3.11 or higher
- Git
- Virtual environment tool (uv recommended)

### Installation

1. Clone the repository:
```bash
git clone https://gitlab.com/your-username/open_deep_research.git
cd open_deep_research
```

2. Create and activate a virtual environment:
```bash
uv venv
# On Windows:
.venv\Scripts\activate
# On Linux/macOS:
source .venv/bin/activate
```

3. Install dependencies:
```bash
uv pip install -r pyproject.toml
```

4. Configure environment settings:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Launch the research agent:
```bash
uvx --refresh --from "langgraph-cli[inmem]" --with-editable . --python 3.11 langgraph dev --allow-blocking
```

Access the application at:
- API: http://127.0.0.1:2024
- Studio UI: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
- API Documentation: http://127.0.0.1:2024/docs

## Local AI Integration with Ollama

Open Deep Research includes comprehensive support for local AI models through Ollama integration, enabling completely private research workflows without external API dependencies.

### Ollama Setup

1. Install Ollama from [ollama.ai](https://ollama.ai)

2. Download recommended models:
```bash
ollama pull llama3.2:3b    # Fast model for quick tasks
ollama pull llama3.1:8b    # High-quality model for detailed analysis
```

3. Configure your `.env` file for local models:
```env
# Ollama Configuration
SUMMARIZATION_MODEL=ollama:llama3.2:3b
RESEARCH_MODEL=ollama:llama3.1:8b
COMPRESSION_MODEL=ollama:llama3.2:3b
FINAL_REPORT_MODEL=ollama:llama3.1:8b

# Search Configuration (Tavily recommended for local setups)
SEARCH_API=tavily
TAVILY_API_KEY=your_tavily_api_key
```

### Structured Output Support

The Ollama integration includes a specialized `StructuredOutputWrapper` that enables structured output compatibility with models that don't natively support this feature. This wrapper:

- Automatically handles JSON schema generation
- Implements retry logic for malformed outputs
- Provides fallback mechanisms for parsing errors
- Maintains compatibility with LangChain's structured output interface

## Architecture

Open Deep Research uses a multi-model architecture optimized for different research tasks:

- **Summarization Model**: Processes search results and external content
- **Research Model**: Conducts primary research and analysis
- **Compression Model**: Consolidates findings from multiple sources
- **Final Report Model**: Generates comprehensive research reports

## Configuration Options

### General Settings

- **Max Structured Output Retries**: Maximum retry attempts for structured output parsing (default: 3)
- **Allow Clarification**: Enable researcher clarification questions (default: true)
- **Max Concurrent Research Units**: Parallel research unit limit (default: 5)

### Research Configuration

- **Search API**: Choose from Tavily, OpenAI Web Search, Anthropic Web Search, or None
- **Max Researcher Iterations**: Research supervision reflection cycles (default: 3)
- **Max React Tool Calls**: Tool calling iteration limit per research step (default: 5)

### Model Requirements

All configured models must support:
1. Structured output generation
2. Tool calling functionality
3. Compatible search API integration (when applicable)

## Deployment Options

### Local Development
Use the quickstart instructions above for local development and testing.

### Production Deployment
Deploy to LangGraph Platform for production environments with scaling and monitoring capabilities.

### Private Cloud Deployment
The Ollama integration enables complete private cloud deployment without external API dependencies, suitable for organizations with strict data privacy requirements.

## Project Structure

```
src/
├── open_deep_research/          # Core research agent implementation
│   ├── configuration.py         # Configuration management
│   ├── deep_researcher.py      # Main research workflow
│   ├── ollama_utils.py         # Ollama integration utilities
│   ├── prompts.py              # Research prompts and templates
│   ├── state.py                # Application state management
│   └── utils.py                # Utility functions
├── legacy/                      # Alternative implementations
└── security/                    # Authentication and security
tests/                          # Evaluation and testing framework
examples/                       # Usage examples and documentation
```

## Legacy Implementations

The `src/legacy/` directory contains two alternative research implementations:

1. **Workflow Implementation**: Plan-and-execute architecture with human-in-the-loop planning
2. **Multi-Agent Implementation**: Supervisor-researcher architecture with parallel processing

See `src/legacy/legacy.md` for detailed documentation of these approaches.

## Contributing

This project uses standard Python development practices:

1. Fork the repository
2. Create a feature branch
3. Implement changes with appropriate tests
4. Submit a pull request

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Support

For technical support and documentation:
- Review the examples/ directory for usage patterns
- Check the tests/ directory for evaluation frameworks
- Consult the legacy implementations for alternative approaches

## Security Considerations

When deploying with Ollama:
- Models run entirely on your infrastructure
- No data transmission to external services (except search APIs)
- Suitable for processing sensitive or proprietary information
- Consider network isolation for maximum security
