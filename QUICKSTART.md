# Quick Start Guide

Get Open Deep Research with Ollama integration running in under 10 minutes!

## 🚀 One-Command Setup (Windows)

```bash
git clone https://gitlab.com/aditya.raj6/open-deep-research-tool-ollama.git
cd open-deep-research-tool-ollama
setup.bat
```

## 🐧 One-Command Setup (Linux/macOS)

```bash
git clone https://gitlab.com/aditya.raj6/open-deep-research-tool-ollama.git
cd open-deep-research-tool-ollama
chmod +x setup.sh && ./setup.sh
```

## 🤖 Ollama Installation

1. **Install Ollama**
   ```bash
   # Visit https://ollama.ai and download for your OS
   # Or use package managers:
   
   # Windows (using winget)
   winget install Ollama.Ollama
   
   # macOS (using brew)
   brew install ollama
   
   # Linux (using curl)
   curl -fsSL https://ollama.ai/install.sh | sh
   ```

2. **Download AI Models**
   ```bash
   # Fast model for quick tasks
   ollama pull llama3.2:3b
   
   # High-quality model for detailed research
   ollama pull llama3.1:8b
   ```

## 🔑 Get Search API Key

1. **Sign up for Tavily** (recommended): https://tavily.com
2. **Get your API key** from the dashboard
3. **Add to .env file**:
   ```env
   TAVILY_API_KEY=your_actual_api_key_here
   ```

## ▶️ Launch the Application

```bash
# Activate virtual environment (if not already active)
# Windows:
.venv\Scripts\activate

# Linux/macOS:
source .venv/bin/activate

# Start the research agent
uvx --refresh --from "langgraph-cli[inmem]" --with-editable . --python 3.11 langgraph dev --allow-blocking
```

## 🌐 Access Your Research Agent

Open your browser and navigate to:
- **Studio UI**: https://smith.langchain.com/studio/?baseUrl=http://127.0.0.1:2024
- **API**: http://127.0.0.1:2024
- **Docs**: http://127.0.0.1:2024/docs

## 📝 First Research Query

Try asking: *"What are the latest developments in quantum computing for 2024?"*

## 🔧 Configuration Options

Edit `.env` file to customize:

```env
# Use faster models for quicker responses
RESEARCH_MODEL=ollama:llama3.2:3b

# Use larger models for better quality
RESEARCH_MODEL=ollama:llama3.1:8b

# Adjust concurrency for your hardware
MAX_CONCURRENT_RESEARCH_UNITS=2  # Lower for slower machines
MAX_CONCURRENT_RESEARCH_UNITS=5  # Higher for powerful machines
```

## 🛠️ Troubleshooting

**Ollama not connecting?**
```bash
# Check if Ollama is running
ollama list

# Restart Ollama service
# Windows: Restart from system tray
# Linux/macOS: sudo systemctl restart ollama
```

**Models not downloading?**
```bash
# Check Ollama status
ollama --version

# Re-download models
ollama pull llama3.2:3b --insecure
```

**Dependencies failing?**
```bash
# Update pip
pip install --upgrade pip

# Try with specific Python version
python3.11 -m pip install -e .
```

## 🎯 What's Next?

- **Explore Examples**: Check the `examples/` folder for research templates
- **Customize Prompts**: Edit `src/open_deep_research/prompts.py`
- **Add More Models**: Configure additional Ollama models in `.env`
- **Scale Up**: Deploy to cloud with LangGraph Platform

## 🔒 Privacy Benefits

✅ **All AI processing happens locally**  
✅ **No data sent to OpenAI/Anthropic**  
✅ **Only search queries go to Tavily**  
✅ **Perfect for sensitive research**  

## 📚 Need Help?

- **Documentation**: See `README.md` for detailed setup
- **Examples**: Browse `examples/` directory
- **Issues**: Report bugs on GitLab
- **Configuration**: Check `.env.example` for all options

---

**Total setup time: ~5-10 minutes** ⚡
