@echo off
echo ============================================
echo Open Deep Research Setup Script
echo ============================================
echo.

echo Step 1: Setting up Python virtual environment...
python -m venv .venv
if errorlevel 1 (
    echo Error: Failed to create virtual environment
    echo Please ensure Python 3.11+ is installed
    pause
    exit /b 1
)

echo Step 2: Activating virtual environment...
call .venv\Scripts\activate.bat

echo Step 3: Installing dependencies...
pip install --upgrade pip
pip install -e .
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)

echo Step 4: Setting up environment configuration...
if not exist .env (
    copy .env.example .env
    echo Created .env file from template
) else (
    echo .env file already exists
)

echo.
echo ============================================
echo Setup completed successfully!
echo ============================================
echo.
echo Next steps:
echo 1. Install Ollama from https://ollama.ai
echo 2. Download models: ollama pull llama3.2:3b ^&^& ollama pull llama3.1:8b
echo 3. Edit .env file with your API keys (especially TAVILY_API_KEY)
echo 4. Run: uvx --refresh --from "langgraph-cli[inmem]" --with-editable . --python 3.11 langgraph dev --allow-blocking
echo.
echo Press any key to exit...
pause >nul
