#!/usr/bin/env python3
"""
List all available agents in the DigitalOcean account
"""

import requests
import json
import keyring

def list_agents():
    """List all agents in the account"""
    
    # Get API key
    try:
        api_key = keyring.get_password('memex', 'Digital Ocean')
        if not api_key:
            print("❌ No DigitalOcean API key found")
            return
    except Exception as e:
        print(f"❌ Error getting API key: {e}")
        return
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    print("🔍 Listing all agents in DigitalOcean account...\n")
    
    try:
        url = "https://api.digitalocean.com/v2/gen-ai/agents"
        response = requests.get(url, headers=headers, timeout=30)
        
        if response.status_code == 200:
            data = response.json()
            agents = data.get("agents", [])
            
            if agents:
                print(f"✓ Found {len(agents)} agent(s):")
                print("-" * 80)
                
                for i, agent in enumerate(agents, 1):
                    print(f"{i}. Name: {agent.get('name', 'Unknown')}")
                    print(f"   ID: {agent.get('id', 'Unknown')}")
                    print(f"   Status: {agent.get('status', 'Unknown')}")
                    print(f"   Created: {agent.get('created_at', 'Unknown')}")
                    
                    # Check endpoint info
                    endpoint = agent.get("endpoint", {})
                    if endpoint:
                        print(f"   Endpoint URL: {endpoint.get('url', 'N/A')}")
                        print(f"   Visibility: {endpoint.get('visibility', 'Unknown')}")
                    
                    print("-" * 80)
                    
                # Look for Sahara AI specifically
                sahara_agents = [a for a in agents if 'sahara' in a.get('name', '').lower() or 'xrpl' in a.get('name', '').lower()]
                if sahara_agents:
                    print(f"\n🎯 Found potential Sahara AI/XRPL agents:")
                    for agent in sahara_agents:
                        print(f"   - {agent.get('name')}: {agent.get('id')}")
                        
            else:
                print("📋 No agents found in this account")
                print("\nℹ️  This could mean:")
                print("  - No agents have been created yet")
                print("  - The API key doesn't have access to this resource")
                print("  - The agents are in a different workspace/project")
                
        else:
            print(f"❌ Failed to list agents: HTTP {response.status_code}")
            print(f"Response: {response.text}")
            
            # Check if it's a permissions issue
            if response.status_code == 403:
                print("\nℹ️  This appears to be a permissions issue.")
                print("  Make sure your DigitalOcean API token has 'read' scope for AI Platform resources.")
            elif response.status_code == 404:
                print("\nℹ️  The AI Platform might not be available in your account.")
                print("  Check if you have access to DigitalOcean's Gradient AI Platform.")
                
    except Exception as e:
        print(f"❌ Error listing agents: {e}")

if __name__ == "__main__":
    list_agents()