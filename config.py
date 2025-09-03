# Transport Planning System Configuration

# MCP Server Endpoints
ROUTE_PLANNING_SERVER = "http://localhost:8000/mcp/"
LTA_SERVER = "http://localhost:8001/mcp/"  # Singapore LTA MCP Server
CALENDAR_SERVER = "http://localhost:8002/mcp/"  # Google Calendar MCP Server

# Default Settings
DEFAULT_HOME_LOCATION = "Jurong East, Singapore"
DEFAULT_TRAVEL_BUFFER = 20  # 20% buffer time
AVERAGE_TRAVEL_TIME = 45  # minutes (fallback when no real data)

# Transport Modes
TRANSPORT_MODES = [
    "MRT",
    "Bus", 
    "Walking",
    "Taxi/Grab",
    "Combined"
]

# Common Singapore Locations for Testing
TEST_LOCATIONS = [
    "Marina Bay Sands",
    "Clarke Quay", 
    "Orchard Road",
    "Sentosa Island",
    "Changi Airport",
    "NUS",
    "NTU",
    "CBD Area"
]