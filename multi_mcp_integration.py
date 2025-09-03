"""
Multi-MCP Transport Integration Module

This module handles connections to multiple MCP servers:
- Singapore LTA for real-time transport data
- Google Calendar for event scheduling  
- Route Planning for calculations
"""

from mcp.client.streamable_http import streamablehttp_client
from strands.tools.mcp.mcp_client import MCPClient
from config import *
import asyncio

class MultiMCPManager:
    def __init__(self):
        self.clients = {}
        self.available_servers = []
        
    def add_server(self, name: str, url: str):
        """Add an MCP server connection."""
        try:
            transport = streamablehttp_client(url)
            client = MCPClient(lambda: transport)
            self.clients[name] = client
            self.available_servers.append(name)
            print(f"✅ Connected to {name} server")
        except Exception as e:
            print(f"❌ Failed to connect to {name}: {e}")
    
    def get_all_tools(self):
        """Collect tools from all connected servers."""
        all_tools = []
        for name, client in self.clients.items():
            try:
                with client:
                    tools = client.list_tools_sync()
                    all_tools.extend(tools)
                    print(f"📋 Loaded {len(tools)} tools from {name}")
            except Exception as e:
                print(f"⚠️  Error loading tools from {name}: {e}")
        return all_tools
    
    def setup_default_servers(self):
        """Setup connections to all configured servers."""
        servers = [
            ("Route Planning", ROUTE_PLANNING_SERVER),
            ("Singapore LTA", LTA_SERVER), 
            ("Google Calendar", CALENDAR_SERVER)
        ]
        
        for name, url in servers:
            self.add_server(name, url)
        
        return len(self.available_servers)

class CalendarEventProcessor:
    """Process calendar events for transport planning."""
    
    @staticmethod
    def extract_event_details(event_data):
        """Extract relevant details from calendar event."""
        return {
            'title': event_data.get('summary', 'Untitled Event'),
            'start_time': event_data.get('start', {}).get('dateTime'),
            'location': event_data.get('location', 'Location TBD'),
            'description': event_data.get('description', '')
        }
    
    @staticmethod
    def needs_transport_planning(event):
        """Determine if event requires transport planning."""
        location = event.get('location', '').lower()
        return location and location != 'home' and 'online' not in location

class TransportRouter:
    """Handle route planning and optimization."""
    
    def __init__(self, agent):
        self.agent = agent
        
    def plan_route(self, origin, destination, arrival_time):
        """Plan optimal route between two locations."""
        # Use agent with MCP tools to plan route
        query = f"""
        Plan transport route from {origin} to {destination} 
        arriving by {arrival_time}. Consider:
        1. Real-time bus/MRT schedules
        2. Walking time to stations
        3. Buffer time for delays
        4. Alternative routes
        """
        return self.agent(query)
    
    def get_departure_recommendation(self, event_time, travel_duration):
        """Calculate recommended departure time."""
        return self.agent(f"Calculate departure time from event time {event_time} with {travel_duration} minutes travel")

# Usage example for integration
def create_integrated_system():
    """Create fully integrated transport planning system."""
    
    # Setup multi-MCP connections
    mcp_manager = MultiMCPManager()
    connected_count = mcp_manager.setup_default_servers()
    
    if connected_count == 0:
        print("❌ No MCP servers available. Please start servers first.")
        return None
    
    # Get all available tools
    all_tools = mcp_manager.get_all_tools()
    
    if not all_tools:
        print("❌ No tools available from MCP servers.")
        return None
    
    # Create agent with all tools
    from strands import Agent
    agent = Agent(tools=all_tools)
    
    # Create specialized components
    calendar_processor = CalendarEventProcessor()
    transport_router = TransportRouter(agent)
    
    return {
        'agent': agent,
        'mcp_manager': mcp_manager,
        'calendar_processor': calendar_processor,
        'transport_router': transport_router
    }