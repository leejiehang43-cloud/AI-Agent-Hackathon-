from mcp.client.streamable_http import streamablehttp_client
from strands import Agent
from strands.tools.mcp.mcp_client import MCPClient
import asyncio
from datetime import datetime

# MCP Server Connections
def create_route_planning_transport():
    return streamablehttp_client("http://localhost:8000/mcp/")

def create_lta_transport():
    # Singapore LTA MCP Server (when running)
    return streamablehttp_client("http://localhost:8001/mcp/")

def create_calendar_transport():
    # Google Calendar MCP Server (when running)
    return streamablehttp_client("http://localhost:8002/mcp/")

class TransportPlanningAgent:
    def __init__(self):
        self.route_client = MCPClient(create_route_planning_transport)
        # Add other clients when servers are available
        # self.lta_client = MCPClient(create_lta_transport)
        # self.calendar_client = MCPClient(create_calendar_transport)
        
    def plan_daily_routes(self, home_location="Your Home Address"):
        """Plan routes for all calendar events today."""
        with self.route_client:
            tools = self.route_client.list_tools_sync()
            agent = Agent(tools=tools)
            
            # Example planning scenarios
            scenarios = [
                {
                    "event": "Meeting at Marina Bay Sands",
                    "time": "2024-01-15T14:00:00",
                    "location": "Marina Bay Sands, Singapore"
                },
                {
                    "event": "Dinner at Clarke Quay", 
                    "time": "2024-01-15T19:30:00",
                    "location": "Clarke Quay, Singapore"
                }
            ]
            
            print("🚌 DAILY TRANSPORT PLANNING 🚌\n")
            
            for scenario in scenarios:
                print(f"📅 Event: {scenario['event']}")
                print(f"🕐 Time: {scenario['time']}")
                print(f"📍 Location: {scenario['location']}")
                
                # Calculate travel time (estimated 45 minutes for demo)
                travel_time = 45
                buffered_time = agent(f"Calculate travel time with 25% buffer for {travel_time} minutes")
                print(f"⏱️  Travel Time (with buffer): {buffered_time}")
                
                # Calculate departure time
                departure = agent(f"Calculate departure time from event time {scenario['time']} with {travel_time + 11} minutes travel")
                print(f"🚀 Recommended Departure: {departure}")
                
                # Create route summary
                summary = agent(f"Generate route planning summary from '{home_location}' to '{scenario['location']}' departing at calculated time with {travel_time + 11} minutes travel")
                print(f"📋 Route Summary:\n{summary}")
                print("-" * 50)
    
    def get_real_time_updates(self):
        """Get real-time transport updates (when LTA server is connected)."""
        print("🔄 Real-time Transport Updates:")
        print("• Connect Singapore LTA MCP server for live bus arrivals")
        print("• Connect Google Calendar MCP server for event sync")
        print("• Integration ready for multi-server setup")

# Main execution
if __name__ == "__main__":
    planner = TransportPlanningAgent()
    
    print("=" * 60)
    print("🌟 SINGAPORE TRANSPORT PLANNING SYSTEM 🌟")
    print("=" * 60)
    
    # Plan routes for the day
    planner.plan_daily_routes("Jurong East, Singapore")
    
    print("\n")
    planner.get_real_time_updates()
    
    print("\n" + "=" * 60)
    print("✅ Transport planning complete!")
    print("Next steps: Connect LTA and Calendar MCP servers")
    print("=" * 60)
