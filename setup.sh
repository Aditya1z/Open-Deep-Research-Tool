#!/bin/bash

echo "============================================"
echo "Open Deep Research Setup Script"
echo "============================================"
echo

# Check if Python 3.11+ is available
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed"
    echo "Please install Python 3.11 or higher"
    exit 1
fi

echo "Step 1: Setting up Python virtual environment..."
python3 -m venv .venv
if [ $? -ne 0 ]; then
    echo "Error: Failed to create virtual environment"
    echo "Please ensure Python 3.11+ is installed"
    exit 1
fi

echo "Step 2: Activating virtual environment..."
source .venv/bin/activate

echo "Step 3: Installing dependencies..."
pip install --upgrade pip
pip install -e .
if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies"
    exit 1
fi

echo "Step 4: Setting up environment configuration..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "Created .env file from template"
else
    echo ".env file already exists"
fi

echo
echo "============================================"
echo "Setup completed successfully!"
echo "============================================"
echo
echo "Next steps:"
echo "1. Install Ollama from https://ollama.ai"
echo "2. Download models: ollama pull llama3.2:3b && ollama pull llama3.1:8b"
echo "3. Edit .env file with your API keys (especially TAVILY_API_KEY)"
echo "4. Run: uvx --refresh --from \"langgraph-cli[inmem]\" --with-editable . --python 3.11 langgraph dev --allow-blocking"
echo
