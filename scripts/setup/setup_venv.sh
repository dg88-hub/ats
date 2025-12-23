#!/bin/bash

echo "🚀 Setting up EnterpriseQA-MasterFramework environment..."

# Check if python3.10 is installed
if ! command -v python3.10 &> /dev/null; then
    echo "❌ Python 3.10 is not installed. Please install it first."
    exit 1
fi

# Check if poetry is installed
if ! command -v poetry &> /dev/null; then
    echo "📦 Installing Poetry..."
    curl -sSL https://install.python-poetry.org | python3 -
fi

# Install dependencies
echo "📦 Installing dependencies with Poetry..."
poetry install

echo "✅ Setup complete! You can now run tests with 'make test'"
echo "ℹ️  To activate the shell, run 'poetry shell'"
