# Singapore Transport Planning System

## Overview
An intelligent transport planning system that integrates multiple MCP (Model Context Protocol) servers to automatically plan routes based on calendar events.

## Features
- 🗓️ **Calendar Integration**: Sync with Google Calendar events
- 🚌 **Real-time Transport**: Singapore LTA bus/MRT data
- 🧠 **Smart Planning**: AI-powered route optimization
- ⏰ **Time Management**: Automatic departure time calculation
- 📱 **Multi-modal**: Bus, MRT, walking, taxi options

## Architecture

### MCP Servers
1. **Route Planning Server** (Port 8000) - Core calculations
2. **Singapore LTA Server** (Port 8001) - Real-time transport data  
3. **Google Calendar Server** (Port 8002) - Event synchronization

### Key Components
- `server.py` - Route planning MCP server
- `agent.py` - Main transport planning agent
- `multi_mcp_integration.py` - Multi-server coordination
- `config.py` - System configuration

## Quick Start

### 1. Setup Environment
```bash
# Install dependencies
pip install -r requirements.txt

# Make setup script executable
chmod +x setup.sh
```

### 2. Start Core Server
```bash
# Start route planning server
python server.py
```

### 3. Setup External MCP Servers

**Singapore LTA Server:**
```bash
git clone https://github.com/arjunkmrm/mcp-sg-lta
cd mcp-sg-lta
npm install
npm start  # Runs on port 8001
```

**Google Calendar Server:**
```bash
git clone https://github.com/deciduus/calendar-mcp
cd calendar-mcp
npm install
npm start  # Runs on port 8002
```

### 4. Run Transport Planning
```bash
python agent.py
```

## Usage Examples

### Basic Route Planning
```python
from multi_mcp_integration import create_integrated_system

# Create integrated system
system = create_integrated_system()
agent = system['agent']

# Plan route
response = agent("Plan route from Jurong East to Marina Bay Sands arriving by 2:00 PM")
```

### Calendar-Based Planning
```python
# Get today's events and plan all routes
response = agent("Check my calendar for today and plan transport for all events from my home")
```

### Real-time Updates
```python
# Get live bus arrival times
response = agent("What's the next bus arrival at Jurong East MRT station?")
```

## Configuration

Edit `config.py` to customize:
- Default home location
- Travel time buffers
- Server endpoints
- Transport preferences

## System Flow

1. **Event Detection**: Agent reads calendar events
2. **Location Extraction**: Parses event locations
3. **Route Calculation**: Determines optimal transport route
4. **Time Planning**: Calculates departure times with buffers
5. **Real-time Updates**: Checks live transport data
6. **Recommendations**: Provides complete travel plan

## API Tools Available

### Route Planning Server Tools
- `calculate_travel_buffer(travel_minutes, buffer_percent)`
- `calculate_departure_time(event_time, travel_minutes)`
- `extract_location(event_description)`
- `create_route_summary(origin, destination, departure_time, travel_time)`

### Singapore LTA Tools (when connected)
- Bus arrival predictions
- MRT service status
- Real-time disruptions
- Route information

### Google Calendar Tools (when connected)
- Event listing
- Event creation
- Location parsing
- Time zone handling

## Example Output

```
🚌 DAILY TRANSPORT PLANNING 🚌

📅 Event: Meeting at Marina Bay Sands
🕐 Time: 2024-01-15T14:00:00
📍 Location: Marina Bay Sands, Singapore
⏱️ Travel Time (with buffer): 56 minutes
🚀 Recommended Departure: 2024-01-15T13:04:00

📋 Route Summary:
{
  "origin": "Jurong East, Singapore",
  "destination": "Marina Bay Sands, Singapore", 
  "departure_time": "2024-01-15T13:04:00",
  "estimated_travel_time": "56 minutes",
  "recommendation": "Leave at 2024-01-15T13:04:00 to arrive on time"
}
```

## Troubleshooting

### Common Issues
1. **MCP Server Connection Failed**
   - Ensure servers are running on correct ports
   - Check firewall settings
   - Verify server URLs in config.py

2. **No Calendar Events Found**
   - Check Google Calendar MCP server setup
   - Verify authentication credentials
   - Ensure calendar permissions

3. **Transport Data Unavailable**
   - Confirm Singapore LTA MCP server is running
   - Check API key configuration
   - Verify network connectivity

## Next Steps
- Add more transport modes (cycling, car-sharing)
- Implement cost optimization
- Add weather considerations
- Create mobile app interface
- Integrate with more calendar providers

## Contributing
1. Fork the repository
2. Create feature branch
3. Add tests for new functionality
4. Submit pull request

## License
MIT License - see LICENSE file for details