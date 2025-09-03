from mcp.server import FastMCP
from datetime import datetime, timedelta
import json

mcp = FastMCP("Route Planning Server")

@mcp.tool(description="Calculate travel time with buffer")
def calculate_travel_buffer(travel_minutes: int, buffer_percent: int = 20) -> int:
    """Add buffer time to travel duration."""
    return travel_minutes + (travel_minutes * buffer_percent // 100)

@mcp.tool(description="Calculate departure time from event time")
def calculate_departure_time(event_time: str, travel_minutes: int) -> str:
    """Calculate when to leave based on event time and travel duration."""
    try:
        event_dt = datetime.fromisoformat(event_time.replace('Z', '+00:00'))
        departure_dt = event_dt - timedelta(minutes=travel_minutes)
        return departure_dt.isoformat()
    except:
        return "Invalid time format"

@mcp.tool(description="Parse location from calendar event")
def extract_location(event_description: str) -> str:
    """Extract location information from event description."""
    # Simple location extraction logic
    lines = event_description.split('\n')
    for line in lines:
        if 'location:' in line.lower() or 'venue:' in line.lower() or 'at:' in line.lower():
            return line.split(':', 1)[1].strip()
    return "Location not specified"

@mcp.tool(description="Generate route planning summary")
def create_route_summary(origin: str, destination: str, departure_time: str, travel_time: int) -> str:
    """Create a formatted route planning summary."""
    summary = {
        "origin": origin,
        "destination": destination,
        "departure_time": departure_time,
        "estimated_travel_time": f"{travel_time} minutes",
        "recommendation": f"Leave at {departure_time} to arrive on time"
    }
    return json.dumps(summary, indent=2)

mcp.run(transport="streamable-http")