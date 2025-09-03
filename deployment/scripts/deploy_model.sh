#!/bin/bash

# Deploy Model Script for Spark ML Classification Project

set -e

echo "🚀 Starting model deployment..."

# Check if we're in the right directory
if [ ! -f "../../requirements.txt" ]; then
    echo "❌ Error: Please run this script from the project root directory"
    exit 1
fi

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r ../../requirements.txt

# Run tests
echo "🧪 Running tests..."
cd ../../tests
python -m pytest unit_tests/ -v

# Run the main pipeline
echo "🔄 Running main pipeline..."
cd ../src
python main_pipeline.py

echo "✅ Model deployment completed successfully!"
echo "📊 Check the results in the results/ directory"
