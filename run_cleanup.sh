#!/bin/bash
# macOS Cleanup Tool Launcher

cd "$(dirname "$0")"

echo "🧹 Starting macOS Cleanup Tool..."
echo ""

# Check Python version
python3 --version > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "❌ Error: Python 3 is not installed"
    echo ""
    echo "Please install Python 3.7+ from https://python.org"
    echo "or run: brew install python3"
    exit 1
fi

# Run the application
python3 macos_cleanup.py
