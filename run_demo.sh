#!/bin/bash

echo "🚀 Launching Spark ML Demo..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Virtual environment not found. Running setup..."
    ./setup.sh
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Run the demo
echo "🎯 Running Spark ML Demo..."
python spark_demo.py

echo ""
echo "✅ Demo completed! Check the output folders for results."
