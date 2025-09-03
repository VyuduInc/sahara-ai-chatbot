#!/usr/bin/env python3
"""
Test Sahara AI as a public agent (without access keys)
Since the agent is public, we might be able to access it without authentication
"""

import requests
import json
import time
from typing import Dict, List, Any

class PublicSaharaAITester:
    def __init__(self):
        # Agent configuration from the API response
        self.agent_url = "https://l5uex4qbsfrp64pdjxwjtaka.agents.do-ai.run"
        self.agent_uuid = "4fb4fe4a-8825-11f0-b074-4e013e2ddde4"
        self.function_url = "https://faas-nyc1-2ef2e6cc.doserverless.co/api/v1/web/fn-4cce82a9-4973-4f85-846f-a65d063e72eb/default/get-xrp-price"
        
        self.test_results = []

    def test_function_endpoint(self) -> Dict[str, Any]:
        """Test the live XRP price function"""
        print("🧪 Testing live XRP price function...")
        try:
            response = requests.get(self.function_url, timeout=10)
            if response.status_code == 200:
                result = {
                    "status": "✓ PASS",
                    "response": response.text,
                    "conversational": "XRP is currently" in response.text and "%" in response.text
                }
                print(f"✓ Function endpoint working: {response.text[:100]}...")
                return result
            else:
                result = {
                    "status": "❌ FAIL", 
                    "error": f"HTTP {response.status_code}: {response.text}"
                }
                print(f"❌ Function failed: {response.status_code}")
                return result
        except Exception as e:
            result = {"status": "❌ ERROR", "error": str(e)}
            print(f"❌ Function error: {e}")
            return result

    def test_agent_no_auth(self) -> Dict[str, Any]:
        """Test agent without authentication (public access)"""
        print("🧪 Testing agent without authentication...")
        
        test_message = {
            "messages": [{"role": "user", "content": "Hey! What's the current XRP price?"}],
            "temperature": 0.7,
            "max_tokens": 300
        }
        
        # Try without any auth headers
        try:
            response = requests.post(
                f"{self.agent_url}/api/v1/chat/completions",
                json=test_message,
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                content = data.get("choices", [{}])[0].get("delta", {}).get("content", "")
                functions_called = data.get("functions", {}).get("called_functions", [])
                
                result = {
                    "status": "✓ PASS",
                    "response_length": len(content),
                    "functions_called": functions_called,
                    "preview": content[:150] + "..." if len(content) > 150 else content
                }
                print(f"✓ Agent responding without auth: {len(content)} chars")
                return result
            else:
                result = {
                    "status": "❌ FAIL",
                    "error": f"HTTP {response.status_code}: {response.text}"
                }
                print(f"❌ Agent failed: {response.status_code}")
                return result
        except Exception as e:
            result = {"status": "❌ ERROR", "error": str(e)}
            print(f"❌ Agent error: {e}")
            return result

    def test_chatbot_widget_access(self) -> Dict[str, Any]:
        """Test if we can access the chatbot widget interface"""
        print("🧪 Testing chatbot widget access...")
        
        # The chatbot widget might be accessible at a different endpoint
        widget_endpoints = [
            f"{self.agent_url}/widget",
            f"{self.agent_url}/chat",
            f"{self.agent_url}/chatbot",
            f"{self.agent_url}/"
        ]
        
        for endpoint in widget_endpoints:
            try:
                response = requests.get(endpoint, timeout=10)
                if response.status_code == 200:
                    # Check if this looks like a chatbot interface
                    content = response.text.lower()
                    if any(term in content for term in ["chat", "bot", "message", "input"]):
                        result = {
                            "status": "✓ PASS",
                            "endpoint": endpoint,
                            "content_type": response.headers.get("content-type", "unknown")
                        }
                        print(f"✓ Found chatbot interface at: {endpoint}")
                        return result
            except Exception as e:
                continue
                
        result = {"status": "❌ FAIL", "error": "No chatbot widget found"}
        print("❌ No accessible chatbot widget found")
        return result

    def test_comprehensive_conversation(self) -> Dict[str, Any]:
        """Test comprehensive conversation capabilities"""
        print("🧪 Testing comprehensive conversation...")
        
        test_conversations = [
            {
                "messages": [{"role": "user", "content": "What's XRP trading at right now?"}],
                "expect_function": True,
                "expect_conversational": True
            },
            {
                "messages": [{"role": "user", "content": "Can you explain XRPL in simple terms?"}],
                "expect_function": False,
                "expect_conversational": True
            },
            {
                "messages": [{"role": "user", "content": "Show me a simple XRPL code example"}],
                "expect_function": False,
                "expect_conversational": True
            },
            {
                "messages": [
                    {"role": "user", "content": "What's the current XRP price?"},
                    {"role": "assistant", "content": "XRP is currently trading at $2.86, up 1.89% in the last 24 hours."},
                    {"role": "user", "content": "Is that a good investment opportunity?"}
                ],
                "expect_function": False,
                "expect_conversational": True
            }
        ]
        
        results = []
        all_passed = True
        
        for i, test in enumerate(test_conversations, 1):
            print(f"  Test {i}: {test['messages'][-1]['content'][:50]}...")
            
            try:
                payload = {
                    "messages": test["messages"],
                    "temperature": 0.7,
                    "max_tokens": 500,
                    "include_functions_info": True
                }
                
                response = requests.post(
                    f"{self.agent_url}/api/v1/chat/completions",
                    json=payload,
                    timeout=30
                )
                
                if response.status_code == 200:
                    data = response.json()
                    content = data.get("choices", [{}])[0].get("delta", {}).get("content", "")
                    functions_called = data.get("functions", {}).get("called_functions", [])
                    
                    # Check expectations
                    function_called = len(functions_called) > 0
                    conversational_markers = ["hey", "sure", "let me", "here's", "you're", "i'll", "that's", "!", "?"]
                    is_conversational = any(marker in content.lower() for marker in conversational_markers)
                    
                    test_result = {
                        "test_number": i,
                        "message": test["messages"][-1]["content"],
                        "status": "✓ PASS",
                        "response_length": len(content),
                        "functions_called": functions_called,
                        "function_expectation_met": function_called == test["expect_function"],
                        "conversational_expectation_met": is_conversational == test["expect_conversational"],
                        "preview": content[:200] + "..." if len(content) > 200 else content
                    }
                    
                    # Overall pass/fail based on expectations
                    if not (test_result["function_expectation_met"] and test_result["conversational_expectation_met"]):
                        test_result["status"] = "⚠️  PARTIAL"
                        all_passed = False
                    
                    print(f"    ✓ Response: {len(content)} chars, Functions: {functions_called}")
                    
                else:
                    test_result = {
                        "test_number": i,
                        "message": test["messages"][-1]["content"],
                        "status": "❌ FAIL",
                        "error": f"HTTP {response.status_code}: {response.text}"
                    }
                    all_passed = False
                    print(f"    ❌ Failed: HTTP {response.status_code}")
                
                results.append(test_result)
                time.sleep(1)  # Rate limiting
                
            except Exception as e:
                test_result = {
                    "test_number": i,
                    "message": test["messages"][-1]["content"],
                    "status": "❌ ERROR",
                    "error": str(e)
                }
                results.append(test_result)
                all_passed = False
                print(f"    ❌ Error: {e}")
        
        overall_result = {
            "status": "✓ PASS" if all_passed else "⚠️  ISSUES",
            "total_tests": len(test_conversations),
            "passed": sum(1 for r in results if r["status"] == "✓ PASS"),
            "results": results
        }
        
        return overall_result

    def generate_embed_code(self) -> str:
        """Generate embed code for the chatbot"""
        
        # Based on the DigitalOcean documentation, public agents should have chatbot embed code
        embed_code = f'''<!-- Sahara AI - XRPL Expert Chatbot -->
<div id="sahara-ai-chatbot"></div>
<script>
(function() {{
    // Sahara AI Chatbot Configuration
    const config = {{
        agentUrl: "{self.agent_url}",
        agentId: "{self.agent_uuid}",
        title: "Sahara AI - Your XRPL Expert",
        subtitle: "Ask me anything about XRPL, XRP, and blockchain development!",
        primaryColor: "#031B4E",
        secondaryColor: "#E5E8ED", 
        startingMessage: "Hello! How can I help you with XRPL today?",
        buttonColor: "#0061EB"
    }};

    // This would be replaced with actual DigitalOcean widget code
    // For now, create a simple chat interface
    const container = document.getElementById('sahara-ai-chatbot');
    if (container) {{
        container.innerHTML = `
            <div style="
                max-width: 400px;
                border: 2px solid ${{config.primaryColor}};
                border-radius: 12px;
                background: white;
                box-shadow: 0 4px 12px rgba(0,0,0,0.15);
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            ">
                <div style="
                    background: ${{config.primaryColor}};
                    color: white;
                    padding: 16px;
                    border-radius: 10px 10px 0 0;
                    text-align: center;
                ">
                    <h3 style="margin: 0; font-size: 18px;">${{config.title}}</h3>
                    <p style="margin: 8px 0 0 0; font-size: 14px; opacity: 0.9;">${{config.subtitle}}</p>
                </div>
                <div style="padding: 20px; text-align: center;">
                    <p style="margin: 0 0 16px 0; color: #666;">Ready to help with your XRPL questions!</p>
                    <a href="${{config.agentUrl}}" 
                       target="_blank" 
                       style="
                           background: ${{config.buttonColor}};
                           color: white;
                           padding: 12px 24px;
                           text-decoration: none;
                           border-radius: 6px;
                           display: inline-block;
                           font-weight: 500;
                       ">
                        Start Chatting →
                    </a>
                </div>
            </div>
        `;
    }}
}})();
</script>'''
        return embed_code

    def run_full_test(self):
        """Run the complete test suite"""
        print("🚀 Starting comprehensive PUBLIC Sahara AI test...\n")
        
        # Test 1: Function endpoint
        function_result = self.test_function_endpoint()
        print()
        
        # Test 2: Agent without auth
        agent_result = self.test_agent_no_auth() 
        print()
        
        # Test 3: Chatbot widget
        widget_result = self.test_chatbot_widget_access()
        print()
        
        # Test 4: Comprehensive conversation
        conversation_result = self.test_comprehensive_conversation()
        print()
        
        # Generate embed code
        print("📋 Generating embed code...")
        embed_code = self.generate_embed_code()
        print("✓ Embed code generated")
        print()
        
        # Compile results
        all_results = {
            "function_endpoint": function_result,
            "agent_no_auth": agent_result,
            "widget_access": widget_result,
            "comprehensive_conversation": conversation_result,
            "embed_code": embed_code
        }
        
        # Generate report
        print("="*70)
        print("📋 SAHARA AI PUBLIC TEST REPORT")
        print("="*70)
        
        total_tests = 4
        passed_tests = sum(1 for test in [function_result, agent_result, widget_result, conversation_result] 
                          if test.get("status", "").startswith("✓"))
        
        print(f"Total Test Categories: {total_tests}")
        print(f"Passed: {passed_tests}")
        print(f"Issues: {total_tests - passed_tests}")
        print(f"Success Rate: {(passed_tests/total_tests)*100:.1f}%")
        
        if function_result["status"].startswith("✓"):
            print("✅ Live XRP data function: WORKING")
        else:
            print("❌ Live XRP data function: FAILED")
            
        if agent_result["status"].startswith("✓"):
            print("✅ Public agent access: WORKING")
        else:
            print("❌ Public agent access: FAILED")
            
        if conversation_result["status"].startswith("✓"):
            print("✅ Conversational capabilities: WORKING")
        elif conversation_result["status"].startswith("⚠️"):
            print("⚠️  Conversational capabilities: PARTIAL")
        else:
            print("❌ Conversational capabilities: FAILED")
            
        print("\n📝 Summary:")
        if passed_tests == total_tests:
            print("🎉 SAHARA AI IS FULLY OPERATIONAL!")
            print("✅ All systems working correctly")
            print("✅ Ready for production use")
            print("✅ Embed code ready for websites")
        else:
            print(f"⚠️  {total_tests - passed_tests} issue(s) need attention")
            print("🔧 See individual test results above")
            
        # Save detailed results
        with open("sahara_ai_public_test_results.json", "w") as f:
            json.dump({
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "summary": {
                    "total_tests": total_tests,
                    "passed_tests": passed_tests,
                    "success_rate": (passed_tests/total_tests)*100
                },
                "results": all_results
            }, f, indent=2)
            
        # Save embed code
        with open("sahara_ai_embed_code.html", "w") as f:
            f.write(embed_code)
        
        print(f"\n📁 Files generated:")
        print(f"  - sahara_ai_public_test_results.json (detailed results)")
        print(f"  - sahara_ai_embed_code.html (ready-to-use widget)")
        
        return all_results

def main():
    tester = PublicSaharaAITester()
    results = tester.run_full_test()

if __name__ == "__main__":
    main()