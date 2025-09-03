#!/bin/bash

# Transport Planning System Setup Script

echo "🚀 Setting up Singapore Transport Planning System..."

# Install required dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

echo "🔧 Starting MCP servers..."

# Start Route Planning Server (Port 8000)
echo "Starting Route Planning Server on port 8000..."
python server.py &
SERVER_PID=$!

# Wait for server to start
sleep 3

echo "✅ Route Planning Server started (PID: $SERVER_PID)"

# Instructions for additional servers
echo ""
echo "📋 Next Steps:"
echo "1. Clone and setup Singapore LTA MCP Server:"
echo "   git clone https://github.com/arjunkmrm/mcp-sg-lta"
echo "   cd mcp-sg-lta && npm install && npm start"
echo ""
echo "2. Clone and setup Google Calendar MCP Server:"
echo "   git clone https://github.com/deciduus/calendar-mcp"
echo "   cd calendar-mcp && npm install && npm start"
echo ""
echo "3. Run the transport planning agent:"
echo "   python agent.py"
echo ""
echo "🎯 System ready for transport planning!"

# Keep script running
wait $SERVER_PID