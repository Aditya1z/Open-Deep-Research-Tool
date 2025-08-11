# Open Deep Research Tool

Open Deep Research Tool is a comprehensive, open-source research agent designed for automated deep research across multiple model providers, search tools, and deployment environments. The system supports both cloud-based and local model configurations through Ollama integration, making it suitable for organizations requiring privacy-focused research workflows or high-performance cloud deployments.

## Table of Contents

- [Features](#features)
- [Getting Started](#getting-started)
- [Model Configuration](#model-configuration)
- [Search API Integration](#search-api-integration)
- [Architecture](#architecture)
- [Configuration Options](#configuration-options)
- [Deployment Options](#deployment-options)
- [Project Structure](#project-structure)
- [Examples](#examples)
- [Contributing](#contributing)

## Features

- **Multi-Model Architecture**: Specialized models for different research tasks (summarization, research, compression, final reporting)
- **Hybrid Deployment**: Support for both local Ollama models and cloud-based AI services
- **Multiple Search APIs**: Integration with Tavily, OpenAI Web Search, Anthropic Web Search
- **Structured Output**: Advanced parsing with retry mechanisms for reliable data extraction
- **Concurrent Processing**: Parallel research units for enhanced performance
- **Privacy-Focused**: Complete local deployment option with Ollama integration
- **Enterprise Ready**: Production deployment support with LangGraph Platform

## Getting Started

### Prerequisites

- Python 3.10 or higher
- Git
- Virtual environment tool (uv recommended)
- Optional: Ollama (for local model deployment)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/Aditya1z/Open-Deep-Research-Tool.git
cd Open-Deep-Research-Tool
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
uv pip install -e .
```

4. Configure environment variables (see [Model Configuration](#model-configuration) section)

5. Launch the research agent:
```bash
uvx --refresh --from "langgraph-cli[inmem]" --with-editable . --python 3.11 langgraph dev --allow-blocking
```

### Access Points

Once running, access the application through:
- **API Endpoint**: http://127.0.0.1:2024
- **LangGraph Studio**: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
- **API Documentation**: http://127.0.0.1:2024/docs

## Model Configuration

Open Deep Research Tool supports multiple AI model providers and configurations. You can use cloud-based models for high performance or local models via Ollama for privacy-focused deployments.

### Cloud Model Configuration

#### OpenAI Models
Configure OpenAI models by setting the following environment variables:

```bash
# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key

# Model Selection (recommended configurations)
SUMMARIZATION_MODEL=openai:gpt-4o-mini
RESEARCH_MODEL=openai:gpt-4o
COMPRESSION_MODEL=openai:gpt-4o-mini
FINAL_REPORT_MODEL=openai:gpt-4o

# Optional: Model-specific token limits
SUMMARIZATION_MODEL_MAX_TOKENS=8192
RESEARCH_MODEL_MAX_TOKENS=10000
COMPRESSION_MODEL_MAX_TOKENS=8192
FINAL_REPORT_MODEL_MAX_TOKENS=10000
```

#### Anthropic Models
Configure Anthropic Claude models:

```bash
# Anthropic Configuration
ANTHROPIC_API_KEY=your_anthropic_api_key

# Model Selection
SUMMARIZATION_MODEL=anthropic:claude-3-haiku-20240307
RESEARCH_MODEL=anthropic:claude-3-5-sonnet-20241022
COMPRESSION_MODEL=anthropic:claude-3-haiku-20240307
FINAL_REPORT_MODEL=anthropic:claude-3-5-sonnet-20241022
```

#### Google Vertex AI Models
Configure Google Vertex AI models:

```bash
# Google Cloud Configuration
GOOGLE_APPLICATION_CREDENTIALS=path/to/service-account.json
GOOGLE_CLOUD_PROJECT=your-project-id
GOOGLE_CLOUD_REGION=us-central1

# Model Selection
SUMMARIZATION_MODEL=google:gemini-1.5-flash
RESEARCH_MODEL=google:gemini-1.5-pro
COMPRESSION_MODEL=google:gemini-1.5-flash
FINAL_REPORT_MODEL=google:gemini-1.5-pro
```

#### Azure OpenAI Models
Configure Azure OpenAI models:

```bash
# Azure OpenAI Configuration
AZURE_OPENAI_API_KEY=your_azure_openai_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview

# Model Selection (use your deployment names)
SUMMARIZATION_MODEL=azure:gpt-4o-mini
RESEARCH_MODEL=azure:gpt-4o
COMPRESSION_MODEL=azure:gpt-4o-mini
FINAL_REPORT_MODEL=azure:gpt-4o
```

#### Groq Models
Configure Groq models for high-speed inference:

```bash
# Groq Configuration
GROQ_API_KEY=your_groq_api_key

# Model Selection
SUMMARIZATION_MODEL=groq:llama-3.1-8b-instant
RESEARCH_MODEL=groq:llama-3.1-70b-versatile
COMPRESSION_MODEL=groq:llama-3.1-8b-instant
FINAL_REPORT_MODEL=groq:llama-3.1-70b-versatile
```

### Local Model Configuration with Ollama

Open Deep Research Tool includes comprehensive support for local AI models through Ollama integration, enabling completely private research workflows without external API dependencies.

#### Ollama Setup

1. Install Ollama from [ollama.ai](https://ollama.ai)

2. Download recommended models:
```bash
# Fast models for quick processing
ollama pull llama3.2:3b
ollama pull qwen2.5:7b

# High-quality models for detailed analysis
ollama pull llama3.1:8b
ollama pull llama3.1:70b
ollama pull qwen2.5:14b

# Specialized models
ollama pull deepseek-coder:6.7b    # For technical research
ollama pull mistral:7b             # Alternative option
```

3. Configure environment variables for local models:
```bash
# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434

# Local Model Selection
SUMMARIZATION_MODEL=ollama:llama3.2:3b
RESEARCH_MODEL=ollama:llama3.1:8b
COMPRESSION_MODEL=ollama:llama3.2:3b
FINAL_REPORT_MODEL=ollama:llama3.1:8b

# For high-performance local setup
# RESEARCH_MODEL=ollama:llama3.1:70b
# FINAL_REPORT_MODEL=ollama:llama3.1:70b
```

#### Ollama Performance Optimization

For optimal performance with Ollama:

```bash
# Memory allocation (adjust based on your system)
OLLAMA_NUM_PARALLEL=2
OLLAMA_MAX_LOADED_MODELS=2

# GPU configuration (if available)
OLLAMA_GPU_LAYERS=35  # Adjust based on your GPU memory
```

#### Structured Output Support

The Ollama integration includes a specialized `StructuredOutputWrapper` that enables structured output compatibility with models that don't natively support this feature. This wrapper:

- Automatically handles JSON schema generation
- Implements retry logic for malformed outputs
- Provides fallback mechanisms for parsing errors
- Maintains compatibility with LangChain's structured output interface

### Hybrid Configuration

You can mix cloud and local models for optimal cost and performance:

```bash
# Use fast local models for initial processing
SUMMARIZATION_MODEL=ollama:llama3.2:3b
COMPRESSION_MODEL=ollama:llama3.2:3b

# Use powerful cloud models for complex tasks
RESEARCH_MODEL=openai:gpt-4o
FINAL_REPORT_MODEL=anthropic:claude-3-5-sonnet-20241022

# API Keys for cloud models
OPENAI_API_KEY=your_openai_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key
```

## Search API Integration

Open Deep Research Tool integrates with multiple search APIs to gather comprehensive research data. Configure your preferred search provider based on your needs and model compatibility.

### Tavily Search API (Recommended)

Tavily provides optimized search results for AI applications:

```bash
# Tavily Configuration
SEARCH_API=tavily
TAVILY_API_KEY=your_tavily_api_key
```

**Compatible Models**: All supported model providers
**Best For**: General research, comprehensive coverage, local deployments

### OpenAI Web Search

Native web search integration with OpenAI models:

```bash
# OpenAI Web Search Configuration
SEARCH_API=openai
OPENAI_API_KEY=your_openai_api_key
```

**Compatible Models**: OpenAI models only (gpt-4o, gpt-4o-mini)
**Best For**: Integrated OpenAI workflows, real-time search

### Anthropic Web Search

Native web search integration with Anthropic Claude models:

```bash
# Anthropic Web Search Configuration
SEARCH_API=anthropic
ANTHROPIC_API_KEY=your_anthropic_api_key
```

**Compatible Models**: Anthropic Claude models only
**Best For**: Integrated Anthropic workflows, research with reasoning

### No Search API

Disable web search for document-based or predefined research:

```bash
# Disable Web Search
SEARCH_API=none
```

**Compatible Models**: All supported model providers
**Best For**: Document analysis, internal knowledge base research

### Search Configuration Options

Additional search parameters can be configured:

```bash
# Search result limits
MAX_SEARCH_RESULTS=10
SEARCH_DEPTH=moderate  # Options: basic, moderate, advanced

# Search result processing
ENABLE_SEARCH_SUMMARIZATION=true
SEARCH_RESULT_MAX_LENGTH=5000
```

## Architecture

Open Deep Research Tool employs a sophisticated multi-model architecture optimized for different research tasks, enabling specialized processing at each stage of the research workflow.

### Multi-Model Design

The system utilizes four specialized models, each optimized for specific research functions:

#### Summarization Model
- **Purpose**: Processes and condenses search results and external content
- **Characteristics**: Fast processing, efficient token usage
- **Recommended Models**: 
  - Cloud: `gpt-4o-mini`, `claude-3-haiku`, `gemini-1.5-flash`
  - Local: `llama3.2:3b`, `qwen2.5:7b`

#### Research Model
- **Purpose**: Conducts primary research analysis and synthesis
- **Characteristics**: Advanced reasoning, comprehensive analysis
- **Recommended Models**: 
  - Cloud: `gpt-4o`, `claude-3-5-sonnet`, `gemini-1.5-pro`
  - Local: `llama3.1:8b`, `qwen2.5:14b`

#### Compression Model
- **Purpose**: Consolidates findings from multiple research units
- **Characteristics**: Information synthesis, coherent organization
- **Recommended Models**: 
  - Cloud: `gpt-4o-mini`, `claude-3-haiku`, `gemini-1.5-flash`
  - Local: `llama3.2:3b`, `qwen2.5:7b`

#### Final Report Model
- **Purpose**: Generates comprehensive research reports and documentation
- **Characteristics**: Superior writing quality, structured output
- **Recommended Models**: 
  - Cloud: `gpt-4o`, `claude-3-5-sonnet`, `gemini-1.5-pro`
  - Local: `llama3.1:8b`, `llama3.1:70b` (for high-quality output)

### Research Workflow

1. **Query Analysis**: Initial research question processing and clarification
2. **Research Planning**: Strategic breakdown of research objectives
3. **Parallel Research Units**: Concurrent execution of specialized research tasks
4. **Content Summarization**: Processing and condensing search results
5. **Findings Compression**: Consolidation of research unit outputs
6. **Report Generation**: Final comprehensive report compilation

## Configuration Options

Open Deep Research Tool provides extensive configuration options to customize research behavior, performance, and model selection.

### General Configuration

#### Core Settings
```bash
# Maximum retry attempts for structured output parsing
MAX_STRUCTURED_OUTPUT_RETRIES=3

# Enable researcher clarification questions before starting research
ALLOW_CLARIFICATION=true

# Maximum number of research units to run concurrently
MAX_CONCURRENT_RESEARCH_UNITS=5
```

#### Performance Tuning
```bash
# Research iteration limits
MAX_RESEARCHER_ITERATIONS=3  # Research supervision reflection cycles
MAX_REACT_TOOL_CALLS=5       # Tool calling iterations per research step

# Token limits for each model type
SUMMARIZATION_MODEL_MAX_TOKENS=8192
RESEARCH_MODEL_MAX_TOKENS=10000
COMPRESSION_MODEL_MAX_TOKENS=8192
FINAL_REPORT_MODEL_MAX_TOKENS=10000
```

### Model Requirements

All configured models must support:
1. **Structured Output Generation**: JSON schema compliance and validation
2. **Tool Calling Functionality**: Integration with search APIs and external tools
3. **Compatible Search API Integration**: Alignment with selected search provider

### Advanced Configuration

#### MCP (Model Context Protocol) Integration
```bash
# MCP server configuration for external tool integration
MCP_CONFIG_URL=http://localhost:8080
MCP_CONFIG_TOOLS=web_search,document_analysis
MCP_CONFIG_AUTH_REQUIRED=false
MCP_PROMPT="Additional instructions for MCP tools"
```

#### Environment-Specific Settings
```bash
# Development environment
DEBUG_MODE=true
LOG_LEVEL=INFO
ENABLE_TRACING=true

# Production environment
RATE_LIMIT_ENABLED=true
CACHE_ENABLED=true
MONITORING_ENABLED=true
```

### Configuration Validation

The system automatically validates configuration settings on startup:
- Model compatibility with selected search APIs
- API key availability for cloud models
- Ollama service availability for local models
- Token limit consistency across model types

## Deployment Options

Open Deep Research Tool supports multiple deployment strategies to meet different organizational needs and requirements.

### Local Development

Ideal for development, testing, and small-scale research projects:

```bash
# Quick start for development
uvx --refresh --from "langgraph-cli[inmem]" --with-editable . --python 3.11 langgraph dev --allow-blocking
```

**Features:**
- Immediate setup and testing
- Full debugging capabilities
- Configuration experimentation
- Local model integration

### Docker Deployment

Containerized deployment for consistent environments:

```dockerfile
# Example Dockerfile configuration
FROM python:3.11-slim

WORKDIR /app
COPY . .
RUN pip install -e .

EXPOSE 2024
CMD ["langgraph", "dev", "--host", "0.0.0.0", "--port", "2024"]
```

```bash
# Docker deployment commands
docker build -t open-deep-research .
docker run -p 2024:2024 --env-file .env open-deep-research
```

### Production Deployment with LangGraph Platform

Enterprise-grade deployment with scaling and monitoring:

```bash
# Deploy to LangGraph Platform
langgraph deploy --config langgraph.json
```

**Features:**
- Automatic scaling
- Performance monitoring
- Error tracking and logging
- Load balancing
- High availability

### Private Cloud Deployment

Complete privacy-focused deployment using local models:

**Architecture:**
- Ollama service for local model inference
- Tavily API for search capabilities
- Internal network isolation
- No external API dependencies

```bash
# Private cloud configuration
OLLAMA_BASE_URL=http://internal-ollama:11434
SEARCH_API=tavily
TAVILY_API_KEY=internal_tavily_key
DEPLOYMENT_MODE=private
```

**Security Features:**
- Data never leaves private infrastructure
- Encrypted communications
- Access control and authentication
- Audit logging capabilities

### Kubernetes Deployment

Scalable orchestration for enterprise environments:

```yaml
# Example Kubernetes deployment
apiVersion: apps/v1
kind: Deployment
metadata:
  name: open-deep-research
spec:
  replicas: 3
  selector:
    matchLabels:
      app: open-deep-research
  template:
    metadata:
      labels:
        app: open-deep-research
    spec:
      containers:
      - name: research-agent
        image: open-deep-research:latest
        ports:
        - containerPort: 2024
        envFrom:
        - configMapRef:
            name: research-config
```

## Project Structure

```
open-deep-research-tool/
├── src/
│   ├── open_deep_research/          # Core research agent implementation
│   │   ├── configuration.py         # Configuration management and validation
│   │   ├── deep_researcher.py       # Main research workflow orchestration
│   │   ├── ollama_utils.py          # Ollama integration and utilities
│   │   ├── prompts.py               # Research prompts and templates
│   │   ├── state.py                 # Application state management
│   │   └── utils.py                 # Utility functions and helpers
│   ├── legacy/                      # Alternative research implementations
│   │   ├── configuration.py         # Legacy configuration system
│   │   ├── graph.py                 # Graph-based research workflow
│   │   ├── multi_agent.py           # Multi-agent research system
│   │   ├── prompts.py               # Legacy prompt templates
│   │   ├── state.py                 # Legacy state management
│   │   ├── utils.py                 # Legacy utility functions
│   │   └── tests/                   # Legacy implementation tests
│   └── security/                    # Authentication and security
│       └── auth.py                  # Authentication mechanisms
├── tests/                           # Evaluation and testing framework
│   ├── evaluators.py               # Research quality evaluators
│   ├── pairwise_evaluation.py      # Comparative evaluation methods
│   ├── prompts.py                  # Testing prompt templates
│   ├── run_evaluate.py             # Evaluation execution scripts
│   └── supervisor_parallel_evaluation.py  # Parallel evaluation system
├── examples/                        # Usage examples and documentation
│   ├── arxiv.md                    # ArXiv research example
│   ├── inference-market.md         # Market analysis example
│   ├── inference-market-gpt45.md   # GPT-4.5 analysis example
│   └── pubmed.md                   # Medical research example
├── langgraph.json                  # LangGraph configuration
├── pyproject.toml                  # Project dependencies and metadata
├── setup.bat                       # Windows setup script
├── setup.sh                        # Unix setup script
├── QUICKSTART.md                   # Quick start guide
└── README.md                       # Project documentation
```

### Core Components

#### Research Engine (`src/open_deep_research/`)
- **deep_researcher.py**: Orchestrates the entire research workflow, managing the flow between different research phases
- **configuration.py**: Handles all configuration validation, model selection, and environment setup
- **state.py**: Manages research state, progress tracking, and data flow between components
- **prompts.py**: Contains specialized prompts for different research tasks and model types

#### Model Integration
- **ollama_utils.py**: Provides Ollama-specific utilities including the StructuredOutputWrapper for local model compatibility
- Supports multiple cloud providers: OpenAI, Anthropic, Google Vertex AI, Azure OpenAI, Groq

#### Search Integration
- Tavily API integration for comprehensive web search
- Native search capabilities for OpenAI and Anthropic models
- Configurable search depth and result processing

#### Testing and Evaluation (`tests/`)
- Comprehensive evaluation framework for research quality assessment
- Pairwise comparison methods for model performance evaluation
- Parallel evaluation capabilities for large-scale testing

### Legacy Implementations (`src/legacy/`)

The project includes two alternative research architectures for specialized use cases:

#### 1. Workflow Implementation
- **Architecture**: Plan-and-execute workflow with human-in-the-loop planning
- **Use Case**: Research requiring explicit planning approval and oversight
- **Features**: Interactive planning, step-by-step execution, human feedback integration

#### 2. Multi-Agent Implementation  
- **Architecture**: Supervisor-researcher architecture with parallel processing
- **Use Case**: Complex research requiring multiple specialized agents
- **Features**: Parallel task execution, specialized agent roles, supervisor coordination

See `src/legacy/legacy.md` for detailed documentation of these alternative approaches.

## Examples

The `examples/` directory contains comprehensive research reports demonstrating the system's capabilities across different domains:

### Medical Research (`examples/pubmed.md`)
- Demonstrates integration with medical databases
- Shows structured medical research synthesis
- Example of domain-specific terminology handling

### Academic Research (`examples/arxiv.md`) 
- ArXiv paper analysis and synthesis
- Academic citation management
- Research trend identification

### Market Analysis (`examples/inference-market.md`)
- Business intelligence research
- Market trend analysis
- Competitive landscape assessment

### Technical Analysis (`examples/inference-market-gpt45.md`)
- Technical product evaluation
- Performance benchmarking
- Feature comparison analysis

Each example includes:
- Complete research methodology
- Source documentation and citations
- Structured findings and conclusions
- Reproducible research parameters

## Contributing

We welcome contributions to Open Deep Research Tool. Please follow these guidelines:

### Development Setup
1. Fork the repository
2. Create a feature branch
3. Install development dependencies: `uv pip install -e ".[dev]"`
4. Run tests: `pytest tests/`
5. Submit a pull request

### Contribution Areas
- **Model Integrations**: Adding support for new AI model providers
- **Search APIs**: Implementing additional search service integrations  
- **Evaluation Methods**: Developing new research quality assessment tools
- **Documentation**: Improving guides, examples, and API documentation
- **Performance**: Optimizing research workflows and processing efficiency

### Code Standards
- Follow PEP 8 style guidelines
- Include comprehensive docstrings
- Add tests for new functionality
- Update documentation for changes

### Issue Reporting
- Use GitHub Issues for bug reports and feature requests
- Include detailed reproduction steps
- Specify your environment configuration
- Provide example configurations when relevant

