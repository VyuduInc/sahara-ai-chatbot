# XRPL Expert Chatbot - Deployment Guide

## DigitalOcean Gradient AI Platform Setup

### Prerequisites
1. **DigitalOcean Account**: Sign up at [digitalocean.com](https://digitalocean.com)
2. **Gradient Platform Access**: Navigate to "Gradient AI Platform" in your DO control panel
3. **API Access**: Generate a personal access token for API operations (optional)

### Step 1: Access Gradient AI Platform

1. Log into DigitalOcean Control Panel
2. Click **"Agent Platform"** in the left navigation menu  
3. Select **"Agent Workspaces"** tab
4. Choose or create a workspace for your XRPL agent

### Step 2: Create the XRPL Expert Agent

#### 2.1 Basic Agent Creation
1. Click **"Create Agent"** button
2. Fill in agent details:
   - **Name**: `XRPL Expert`
   - **Description**: `Comprehensive XRP Ledger expert with real-time data and developer guidance`
   - **Tags**: `xrp, xrpl, ripple, blockchain, cryptocurrency, developer`

#### 2.2 Foundation Model Selection
Choose one of these models (recommended in order):
- **GPT-5** (most advanced, if available)
- **GPT-4** (excellent performance)
- **GPT-4 Turbo** (good balance of performance/cost)

#### 2.3 System Instructions
Copy and paste the content from `agent_config/system_prompt.md`:

```
[Paste the complete system prompt from the file]
```

### Step 3: Create and Upload Knowledge Base

#### 3.1 Create Knowledge Base
1. In your agent settings, go to **"Knowledge Bases"** section
2. Click **"Create Knowledge Base"**
3. Name: `XRPL Complete Guide`
4. Description: `Comprehensive XRPL developer and investment knowledge`

#### 3.2 Upload Knowledge Files
Upload these files from the `knowledge_base/` directory:
- `xrpl_overview.md`
- `developer_guide.md` 
- `investment_analysis.md`

#### 3.3 Configure Vector Embeddings
- Select **"OpenAI text-embedding-3-large"** or similar high-quality embedding model
- Enable **"Auto-reindex"** if available

### Step 4: Add Real-Time Data Functions

#### 4.1 Create Network Data Function
1. Go to **"Functions"** section in your agent
2. Click **"Create Function"** 
3. **Function Details**:
   - **Name**: `get_xrpl_network_status`
   - **Description**: `Get real-time XRPL network health, TPS, fees, and validator information`
   - **Runtime**: `Python 3.11`

4. **Function Code**: Copy from `functions/xrpl_network_data.py`
5. **Handler**: `get_complete_network_status`
6. **Timeout**: 30 seconds
7. **Memory**: 512MB

#### 4.2 Create Market Data Function  
1. Create another function:
   - **Name**: `get_xrp_market_data`
   - **Description**: `Get real-time XRP price, volume, market cap, and trading data`
   - **Runtime**: `Python 3.11`

2. **Function Code**: Copy from `functions/market_data.py`
3. **Handler**: `get_complete_market_summary`
4. **Timeout**: 30 seconds
5. **Memory**: 512MB

#### 4.3 Add Dependencies
For both functions, add these dependencies in the function configuration:
```
requests==2.32.5
```

### Step 5: Configure Agent Settings

#### 5.1 Agent Instructions Enhancement
Add function calling instructions to your system prompt:

```
## Available Real-Time Functions

You have access to two key functions for real-time data:

1. **get_xrpl_network_status()**: Call this when users ask about:
   - Network performance or health
   - Current TPS or transaction speed
   - Network fees or costs
   - Validator information
   - XRPL technical status

2. **get_xrp_market_data()**: Call this when users ask about:
   - XRP price or market value
   - Trading volume or market cap
   - Price performance or trends
   - Market analysis or investment data

Always use these functions to provide current, accurate data in your responses.
```

#### 5.2 Agent Routing (Optional)
Set up intelligent routing for different query types:
- **Developer queries** → Emphasize technical documentation + network data
- **Investment queries** → Emphasize market data + fundamental analysis
- **General queries** → Balanced approach with both data sources

#### 5.3 Safety and Guardrails
Configure appropriate guardrails:
- **Financial Advice Disclaimer**: Automatically add disclaimers to investment-related responses
- **Code Safety**: Remind users to test on testnet first
- **Data Freshness**: Always timestamp real-time data responses

### Step 6: Test Your Agent

#### 6.1 Agent Playground Testing
Test these scenarios in the agent playground:

**Network Queries**:
- "What's the current XRPL network status?"
- "How fast are XRPL transactions right now?"
- "What are the current network fees?"

**Market Queries**:
- "What's the XRP price today?"
- "How is XRP performing in the market?"
- "Show me XRP market data"

**Developer Queries**:
- "How do I create an XRPL wallet in JavaScript?"
- "What's the difference between XRP and XRPL?"
- "Show me how to send a payment on XRPL"

**Investment Queries**:
- "Why should I consider investing in XRP?"
- "What are the risks of XRP investment?"
- "How does XRP compare to Bitcoin?"

#### 6.2 Function Testing
Verify that:
- Real-time data is being fetched and displayed
- Network status updates reflect current conditions
- Market data shows recent prices and changes
- Error handling works when APIs are unavailable

### Step 7: Configure Public Access

#### 7.1 Endpoint Configuration
1. Go to **"Agent Settings"** → **"Endpoint"**
2. Change endpoint status from **"Private"** to **"Public"** 
3. This allows embedding without API keys

#### 7.2 Generate Access Keys (Optional)
For API access or private integration:
1. Go to **"Endpoint Access Keys"** section
2. Click **"Create Key"**
3. Name: `XRPL Expert API Key`
4. Save the generated key securely

### Step 8: Get Embedding Code

#### 8.1 Chatbot Widget
1. Go to your agent's **"Overview"** page
2. Click **"Embed"** or **"Integration"** tab
3. Copy the provided HTML embed code:

```html
<script src="https://gradient.digitalocean.com/embed.js"></script>
<div class="gradient-chatbot" data-agent-id="your-agent-id"></div>
```

#### 8.2 API Integration
For custom integrations, use:
```javascript
// API endpoint
const endpoint = "https://api.gradient.digitalocean.com/agents/your-agent-id/chat"

// Headers
{
  "Authorization": "Bearer your-access-key",
  "Content-Type": "application/json"
}

// Payload
{
  "message": "What's the current XRPL network status?",
  "conversation_id": "optional-conversation-id"
}
```

### Step 9: Deploy and Test Embedding

#### 9.1 Test Website
Create a simple test page to verify embedding:

```html
<!DOCTYPE html>
<html>
<head>
    <title>XRPL Expert Test</title>
</head>
<body>
    <h1>XRPL Expert Chatbot Test</h1>
    
    <!-- Your embed code here -->
    <script src="https://gradient.digitalocean.com/embed.js"></script>
    <div class="gradient-chatbot" data-agent-id="your-agent-id"></div>
</body>
</html>
```

#### 9.2 Verification Checklist
- [ ] Chatbot loads and displays properly
- [ ] Real-time network data is current
- [ ] Market data shows recent prices
- [ ] Code examples are accurate and complete
- [ ] Investment information includes disclaimers
- [ ] Agent responds professionally and helpfully

### Step 10: Monitoring and Maintenance

#### 10.1 Usage Analytics
Monitor your agent's performance:
- Response times and success rates
- Most common query types
- User satisfaction metrics
- Function call success/failure rates

#### 10.2 Knowledge Base Updates
Schedule regular updates for:
- New XRPL features and capabilities
- Updated developer documentation
- Market analysis and regulatory changes
- Code examples and best practices

#### 10.3 Function Monitoring
Check function health:
- API rate limits and quotas
- Error rates and timeout issues
- Data source availability
- Performance optimization opportunities

## Success Metrics

Your XRPL Expert chatbot is successful when:
- ✅ Provides accurate, real-time XRPL network data
- ✅ Delivers current XRP market information
- ✅ Offers working code examples for developers
- ✅ Gives balanced investment education with appropriate disclaimers
- ✅ Embeds seamlessly into any website
- ✅ Responds professionally and helpfully to all queries

## Troubleshooting

**Common Issues**:
- **Functions not working**: Check Python dependencies and API endpoints
- **Embedding not appearing**: Verify public endpoint status and HTML syntax  
- **Outdated data**: Check function timeout settings and error handling
- **Poor responses**: Review and refine system prompt instructions

**Support Resources**:
- DigitalOcean Gradient Platform documentation
- DigitalOcean Community forums
- XRPL developer documentation at xrpl.org

Your XRPL Expert chatbot is now ready to educate and assist users with comprehensive, real-time XRPL knowledge!