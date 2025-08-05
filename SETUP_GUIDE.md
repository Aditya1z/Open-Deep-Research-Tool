# Open Deep Research - Setup Guide

Complete setup guide for running Open Deep Research with local Ollama models for privacy and cost-effectiveness.

## 📋 Prerequisites

### System Requirements
- **Python**: 3.11 or higher
- **Operating System**: Windows, macOS, or Linux
- **Memory**: 8GB RAM minimum (16GB recommended for 8B models)
- **Storage**: 10GB free space for models and dependencies

### Required Software
1. **Python 3.11+** - [Download from python.org](https://www.python.org/downloads/)
2. **Git** - [Download from git-scm.com](https://git-scm.com/downloads)
3. **Ollama** - [Download from ollama.ai](https://ollama.ai/download)

## 🚀 Quick Start

### Step 1: Install Ollama

#### Windows
```powershell
# Download and install from https://ollama.ai/download
# Or use winget
winget install ollama
```

#### macOS
```bash
# Download from https://ollama.ai/download
# Or use Homebrew
brew install ollama
```

#### Linux
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Download Ollama Models

```bash
# Start Ollama service (if not auto-started)
ollama serve

# In a new terminal, pull the required models
ollama pull llama3.2:3b    # Fast, lightweight model (2GB)
ollama pull llama3.1:8b    # Higher quality model (4.9GB) - optional

# Verify models are installed
ollama list
```

### Step 3: Clone and Setup Project

```bash
# Clone the repository
git clone <your-gitlab-repo-url>
cd open_deep_research

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install uv
uv pip install -e .
```

### Step 4: Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env file with your settings
```

**Required .env Configuration:**
```env
# Ollama Configuration
OLLAMA_BASE_URL=http://localhost:11434

# Model configurations (adjust based on your downloaded models)
SUMMARIZATION_MODEL=ollama:llama3.2:3b
SUMMARIZATION_MODEL_MAX_TOKENS=2048
RESEARCH_MODEL=ollama:llama3.2:3b
RESEARCH_MODEL_MAX_TOKENS=2048
COMPRESSION_MODEL=ollama:llama3.2:3b
COMPRESSION_MODEL_MAX_TOKENS=2048
FINAL_REPORT_MODEL=ollama:llama3.2:3b
FINAL_REPORT_MODEL_MAX_TOKENS=2048

# Performance settings for local models
MAX_CONCURRENT_RESEARCH_UNITS=2
MAX_RESEARCHER_ITERATIONS=2

# Optional: LangSmith tracing (for monitoring)
LANGSMITH_API_KEY=your_langsmith_key_here
LANGSMITH_PROJECT=open-deep-research
LANGSMITH_TRACING=true

# Skip external APIs (using local models only)
OPENAI_API_KEY=skip
ANTHROPIC_API_KEY=skip
TAVILY_API_KEY=skip
```

### Step 5: Start the Application

```bash
# Make sure Ollama is running
ollama serve

# In another terminal, start the LangGraph server
.venv\Scripts\langgraph.exe dev --allow-blocking

# Or on macOS/Linux:
# .venv/bin/langgraph dev --allow-blocking
```

## 🖥️ Accessing the Interface

Once the server starts, you'll see:
```
🚀 API: http://127.0.0.1:2024
🎨 Studio UI: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
📚 API Docs: http://127.0.0.1:2024/docs
```

### LangSmith Studio (Web Interface)
Open: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024

**How to use:**
1. Click **"New Thread"** to start a conversation
2. Type your research question in the message box
3. Click **"Submit"** to start research
4. Watch the AI conduct research and generate a report

### API Access
Direct API access available at: http://127.0.0.1:2024

## 🔧 Configuration Options

### Model Performance Configurations

#### Option 1: Fastest (3B Model Only)
```env
RESEARCH_MODEL=ollama:llama3.2:3b
FINAL_REPORT_MODEL=ollama:llama3.2:3b
SUMMARIZATION_MODEL=ollama:llama3.2:3b
COMPRESSION_MODEL=ollama:llama3.2:3b
```
- ⚡ **Response Time**: 2-5 seconds
- 💾 **Memory Usage**: ~4GB RAM
- 📝 **Best For**: Quick research, testing

#### Option 2: Balanced (Mixed Models)
```env
RESEARCH_MODEL=ollama:llama3.1:8b          # Complex analysis
FINAL_REPORT_MODEL=ollama:llama3.1:8b      # Detailed reports
SUMMARIZATION_MODEL=ollama:llama3.2:3b     # Quick summaries
COMPRESSION_MODEL=ollama:llama3.2:3b       # Data compression
```
- ⚖️ **Response Time**: 3-8 seconds
- 💾 **Memory Usage**: ~8GB RAM
- 🧠 **Best For**: Production use, quality research

#### Option 3: Highest Quality (8B Models)
```env
RESEARCH_MODEL=ollama:llama3.1:8b
FINAL_REPORT_MODEL=ollama:llama3.1:8b
SUMMARIZATION_MODEL=ollama:llama3.1:8b
COMPRESSION_MODEL=ollama:llama3.1:8b
```
- 🔬 **Response Time**: 5-12 seconds
- 💾 **Memory Usage**: ~12GB RAM
- 🎯 **Best For**: High-quality research, complex topics

### Search Configuration

```env
# Use Tavily for web search (recommended for local models)
SEARCH_API=tavily
TAVILY_API_KEY=your_tavily_key_here

# Or disable web search entirely
SEARCH_API=none
TAVILY_API_KEY=skip
```

## 🐛 Troubleshooting

### Common Issues

#### 1. Ollama Not Running
**Error**: Connection refused to localhost:11434
**Solution**:
```bash
# Start Ollama service
ollama serve

# Verify it's running
curl http://localhost:11434/api/tags
```

#### 2. Model Not Found
**Error**: `model "llama3.2:3b" not found`
**Solution**:
```bash
# Check available models
ollama list

# Pull missing model
ollama pull llama3.2:3b
```

#### 3. Server Won't Start
**Error**: Port already in use
**Solution**:
```bash
# Kill existing processes
# Windows:
taskkill /F /IM python.exe

# macOS/Linux:
pkill -f python

# Restart server
.venv\Scripts\langgraph.exe dev --allow-blocking
```

#### 4. Memory Issues
**Error**: Out of memory or slow responses
**Solution**:
- Use smaller models (3B instead of 8B)
- Reduce concurrency in .env:
```env
MAX_CONCURRENT_RESEARCH_UNITS=1
MAX_RESEARCHER_ITERATIONS=1
```

#### 5. Slow Performance
**Solutions**:
- Ensure Ollama has GPU acceleration enabled
- Use faster storage (SSD recommended)
- Close other memory-intensive applications
- Consider model quantization

### Performance Optimization

#### GPU Acceleration (Recommended)
```bash
# For NVIDIA GPUs - install CUDA support
# Ollama automatically detects and uses CUDA if available

# For Apple Silicon Macs - Metal acceleration is automatic

# Verify GPU usage
ollama run llama3.2:3b "test prompt"
# Check GPU usage in Task Manager/Activity Monitor
```

#### Memory Optimization
```bash
# Configure Ollama memory limits (if needed)
export OLLAMA_MAX_LOADED_MODELS=1
export OLLAMA_MAX_QUEUE=512
```

## 📊 Usage Examples

### Example Research Queries

1. **Technology Research**:
   - "Latest developments in quantum computing 2024"
   - "Comparison of AI frameworks for machine learning"

2. **Market Analysis**:
   - "Electric vehicle market trends and future projections"
   - "Cryptocurrency regulation impact on blockchain adoption"

3. **Academic Research**:
   - "Recent breakthroughs in cancer immunotherapy"
   - "Climate change mitigation strategies effectiveness"

### Expected Response Times
- **Simple queries**: 30-60 seconds
- **Complex research**: 2-5 minutes
- **Comprehensive reports**: 5-10 minutes

## 🔄 Updating and Maintenance

### Update Models
```bash
# Update to latest model versions
ollama pull llama3.2:3b
ollama pull llama3.1:8b

# Remove old versions if needed
ollama rm old_model_name
```

### Update Dependencies
```bash
# Activate virtual environment
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# Update packages
uv pip install -e . --upgrade
```

### Backup Configuration
```bash
# Backup your .env file
cp .env .env.backup

# Version control your configurations
git add .env.example
git commit -m "Update configuration template"
```

## 🚀 Advanced Usage

### Custom Model Integration
To use other Ollama models:

1. **Pull the model**:
```bash
ollama pull your_custom_model
```

2. **Update .env**:
```env
RESEARCH_MODEL=ollama:your_custom_model
```

3. **Test compatibility**:
```bash
# Test the model works with structured output
python -c "
from src.open_deep_research.ollama_utils import test_model
test_model('ollama:your_custom_model')
"
```

### API Integration
```python
import requests

# Direct API call
response = requests.post(
    "http://127.0.0.1:2024/threads",
    json={"messages": [{"role": "user", "content": "Research AI trends"}]}
)
```

### Monitoring and Logging
- **LangSmith Dashboard**: Monitor research quality and performance
- **Local Logs**: Check terminal output for detailed execution logs
- **Resource Monitoring**: Use Task Manager/htop to monitor resource usage

## 📚 Additional Resources

- **Documentation**: `OLLAMA_INTEGRATION_GUIDE.md` - Technical integration details
- **Examples**: `examples/` directory - Sample research queries
- **Support**: Check GitHub issues for common problems
- **Ollama Docs**: https://github.com/jmorganca/ollama/blob/main/docs/README.md

---

## 🎯 Quick Command Reference

```bash
# Essential commands
ollama serve                    # Start Ollama
ollama list                     # List models
ollama pull llama3.2:3b        # Download model
.venv\Scripts\activate          # Activate venv (Windows)
langgraph dev --allow-blocking  # Start server

# Troubleshooting
ollama ps                       # Show running models
taskkill /F /IM python.exe     # Kill Python processes (Windows)
curl http://localhost:11434/api/tags  # Test Ollama connection
```

**Status**: ✅ Ready to start researching with local AI models!
