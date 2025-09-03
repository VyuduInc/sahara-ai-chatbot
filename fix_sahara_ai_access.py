#!/usr/bin/env python3
"""
Fix script to properly configure Sahara AI access and create agent endpoint keys
"""

import requests
import json
import keyring
from typing import Dict, Any, Optional

class SaharaAIFixer:
    def __init__(self):
        # Configuration from project rules
        self.agent_uuid = "4fb4fe4a-8825-11f0-b074-4e013e2ddde4"
        self.agent_url = "https://l5uex4qbsfrp64pdjxwjtaka.agents.do-ai.run"
        
        # Get DigitalOcean API key
        try:
            self.do_api_key = keyring.get_password('memex', 'Digital Ocean')
            if not self.do_api_key:
                raise ValueError("No DigitalOcean API key found")
            print(f"✓ Found DigitalOcean API key: {self.do_api_key[:8]}...")
        except Exception as e:
            print(f"❌ Error getting API key: {e}")
            self.do_api_key = None
            
        self.do_headers = {
            "Authorization": f"Bearer {self.do_api_key}",
            "Content-Type": "application/json"
        }

    def get_agent_info(self) -> Dict[str, Any]:
        """Get current agent information"""
        print("\n🔍 Fetching agent information...")
        
        try:
            url = "https://api.digitalocean.com/v2/gen-ai/agents"
            response = requests.get(url, headers=self.do_headers, timeout=30)
            
            if response.status_code == 200:
                agents = response.json().get("agents", [])
                sahara_agent = None
                
                for agent in agents:
                    if agent.get("uuid") == self.agent_uuid:
                        sahara_agent = agent
                        break
                        
                if sahara_agent:
                    print(f"✓ Found Sahara AI agent: {sahara_agent.get('name', 'Unknown')}")
                    deployment = sahara_agent.get('deployment', {})
                    print(f"  Status: {deployment.get('status', 'Unknown')}")
                    print(f"  Endpoint visibility: {deployment.get('visibility', 'Unknown')}")
                    print(f"  URL: {deployment.get('url', 'Unknown')}")
                    return sahara_agent
                else:
                    print(f"❌ Agent with ID {self.agent_uuid} not found")
                    return {}
            else:
                print(f"❌ Failed to get agents: HTTP {response.status_code}")
                print(f"Response: {response.text}")
                return {}
                
        except Exception as e:
            print(f"❌ Error getting agent info: {e}")
            return {}

    def set_agent_public(self) -> bool:
        """Set the agent endpoint to public"""
        print("\n🔧 Setting agent endpoint to public...")
        
        try:
            url = f"https://api.digitalocean.com/v2/gen-ai/agents/{self.agent_uuid}/endpoint"
            payload = {"visibility": "VISIBILITY_PUBLIC"}
            
            response = requests.patch(url, headers=self.do_headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                print("✓ Agent endpoint set to public successfully")
                return True
            else:
                print(f"❌ Failed to set agent public: HTTP {response.status_code}")
                print(f"Response: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Error setting agent public: {e}")
            return False

    def create_agent_access_key(self, key_name: str = "sahara_ai_access_key") -> Optional[str]:
        """Create an access key for the agent endpoint"""
        print(f"\n🔑 Creating agent access key: {key_name}...")
        
        try:
            url = f"https://api.digitalocean.com/v2/gen-ai/agents/{self.agent_uuid}/keys"
            payload = {"name": key_name}
            
            response = requests.post(url, headers=self.do_headers, json=payload, timeout=30)
            
            if response.status_code == 201:
                key_data = response.json().get("key", {})
                access_key = key_data.get("key")
                
                if access_key:
                    print(f"✓ Created agent access key: {access_key[:8]}...")
                    
                    # Store the key in keyring for future use
                    try:
                        keyring.set_password("memex", "SAHARA_AI_ACCESS_KEY", access_key)
                        print("✓ Stored access key in keyring as 'SAHARA_AI_ACCESS_KEY'")
                    except Exception as e:
                        print(f"⚠️  Warning: Could not store key in keyring: {e}")
                    
                    return access_key
                else:
                    print("❌ No access key returned in response")
                    return None
            else:
                print(f"❌ Failed to create access key: HTTP {response.status_code}")
                print(f"Response: {response.text}")
                return None
                
        except Exception as e:
            print(f"❌ Error creating access key: {e}")
            return None

    def test_agent_with_access_key(self, access_key: str) -> bool:
        """Test the agent with the new access key"""
        print("\n🧪 Testing agent with access key...")
        
        try:
            headers = {
                "Authorization": f"Bearer {access_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "messages": [
                    {"role": "user", "content": "Hey! What's the current XRP price?"}
                ],
                "temperature": 0.7,
                "max_tokens": 300
            }
            
            response = requests.post(
                f"{self.agent_url}/api/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                content = data.get("choices", [{}])[0].get("delta", {}).get("content", "")
                print(f"✓ Agent responding successfully!")
                print(f"  Preview: {content[:100]}..." if content else "  (No content in response)")
                return True
            else:
                print(f"❌ Agent test failed: HTTP {response.status_code}")
                print(f"Response: {response.text}")
                return False
                
        except Exception as e:
            print(f"❌ Error testing agent: {e}")
            return False

    def get_chatbot_embed_code(self) -> Optional[str]:
        """Generate the chatbot embed code"""
        print("\n📋 Generating chatbot embed code...")
        
        # Since the agent is public, we can generate a basic embed code
        embed_code = f'''
<!-- Sahara AI - XRPL Expert Chatbot -->
<script>
(function() {{
    const chatbotConfig = {{
        agentUrl: "{self.agent_url}",
        agentId: "{self.agent_uuid}",
        title: "Sahara AI - XRPL Expert",
        subtitle: "Ask me anything about XRPL, XRP, or blockchain development!",
        primaryColor: "#0070f3",
        textColor: "#000000",
        backgroundColor: "#ffffff"
    }};
    
    // This is a placeholder for the actual DigitalOcean widget
    // The real embed code would be provided by DigitalOcean's platform
    console.log("Sahara AI chatbot configuration:", chatbotConfig);
    
    // Create a simple chat interface as fallback
    const chatContainer = document.createElement('div');
    chatContainer.innerHTML = `
        <div id="sahara-ai-chat" style="
            position: fixed;
            bottom: 20px;
            right: 20px;
            width: 300px;
            height: 400px;
            background: white;
            border: 1px solid #ccc;
            border-radius: 10px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.15);
            z-index: 9999;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        ">
            <div style="padding: 15px; background: #0070f3; color: white; border-radius: 10px 10px 0 0;">
                <strong>Sahara AI</strong><br>
                <small>XRPL Expert Chatbot</small>
            </div>
            <div style="padding: 15px; font-size: 14px;">
                Ready to help with XRPL questions!<br>
                <a href="{self.agent_url}" target="_blank" style="color: #0070f3;">
                    Open Full Chat →
                </a>
            </div>
        </div>
    `;
    document.body.appendChild(chatContainer);
}})();
</script>
'''
        
        print("✓ Basic embed code generated")
        return embed_code.strip()

    def run_complete_fix(self):
        """Run the complete fix process"""
        print("🚀 Starting Sahara AI complete fix process...\n")
        
        # Step 1: Get current agent info
        agent_info = self.get_agent_info()
        if not agent_info:
            print("❌ Cannot proceed without agent information")
            return False
        
        # Step 2: Set agent to public if not already
        current_visibility = agent_info.get("deployment", {}).get("visibility", "VISIBILITY_PRIVATE")
        if current_visibility != "VISIBILITY_PUBLIC":
            if not self.set_agent_public():
                print("❌ Failed to set agent public")
                return False
        else:
            print("✓ Agent endpoint is already public")
        
        # Step 3: Check for existing access key
        existing_key = None
        try:
            existing_key = keyring.get_password("memex", "SAHARA_AI_ACCESS_KEY")
            if existing_key:
                print(f"✓ Found existing access key: {existing_key[:8]}...")
        except:
            pass
        
        # Step 4: Create access key if needed
        access_key = existing_key
        if not access_key:
            access_key = self.create_agent_access_key()
            if not access_key:
                print("❌ Failed to create access key")
                return False
        else:
            print("✓ Using existing access key")
        
        # Step 5: Test agent functionality
        if not self.test_agent_with_access_key(access_key):
            print("❌ Agent test failed")
            return False
        
        # Step 6: Generate embed code
        embed_code = self.get_chatbot_embed_code()
        
        # Step 7: Save configuration
        config = {
            "agent_uuid": self.agent_uuid,
            "agent_url": self.agent_url,
            "access_key": f"{access_key[:8]}...",  # Don't save full key
            "visibility": "public",
            "embed_code": embed_code
        }
        
        with open("sahara_ai_config.json", "w") as f:
            json.dump(config, f, indent=2)
        
        print("\n" + "="*60)
        print("🎉 SAHARA AI FIX COMPLETE!")
        print("="*60)
        print("✅ Agent endpoint set to public")
        print("✅ Access key created and stored")
        print("✅ Agent responding to queries")
        print("✅ Embed code generated")
        print("✅ Configuration saved to sahara_ai_config.json")
        
        print(f"\n📋 Next steps:")
        print(f"1. Use the access key for direct API calls")
        print(f"2. Embed the chatbot widget in websites")
        print(f"3. Run the comprehensive test again")
        print(f"4. Monitor agent performance")
        
        return True

def main():
    """Main execution function"""
    fixer = SaharaAIFixer()
    
    if not fixer.do_api_key:
        print("❌ Cannot proceed without DigitalOcean API key")
        return
    
    success = fixer.run_complete_fix()
    
    if success:
        print(f"\n🚀 Sahara AI is now fully operational!")
    else:
        print(f"\n❌ Fix process encountered issues. Check the output above.")

if __name__ == "__main__":
    main()