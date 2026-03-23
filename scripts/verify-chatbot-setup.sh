#!/bin/bash

# Quick verification script for chatbot setup

echo "🔍 Verifying Chatbot Setup"
echo "=========================="

# Check .env file
if [ -f "presentation-app/ods-demo/.env" ]; then
    echo "✅ .env file exists"
    echo ""
    echo "Configuration:"
    grep "VITE_" presentation-app/ods-demo/.env | sed 's/=.*/=***/' 
else
    echo "❌ .env file not found"
    echo "   Create it from .env.example"
fi

echo ""
echo "📋 Agent IDs:"
echo "  Analytics: ods-analytics-assistant"
echo "  Self-Service: ods-ticket-submission-assistant"

echo ""
echo "🧪 To test chatbots:"
echo "  1. cd presentation-app/ods-demo"
echo "  2. npm run dev"
echo "  3. Navigate to chatbot scenes"
echo "  4. Click chatbot buttons"

echo ""
echo "📊 To test performance:"
echo "  python3 scripts/test-kb-agent-performance.py"
