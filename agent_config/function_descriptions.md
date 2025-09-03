# XRPL Expert Agent - Function Descriptions

## Available Functions for Real-Time Data

The XRPL Expert agent has access to the following real-time data functions that should be called to provide current, accurate information:

### Network Data Functions

#### get_complete_network_status()
**Purpose**: Get comprehensive XRPL network status and health metrics
**Returns**: Formatted string with current network status, TPS, fees, consensus info
**Use When**: User asks about network performance, current status, or "how is XRPL doing"
**Example Triggers**: "What's the current XRPL network status?", "How fast is XRPL right now?", "Is the network healthy?"

#### get_network_info()
**Purpose**: Get detailed technical network information  
**Returns**: JSON with server status, peers, uptime, validation info
**Use When**: User needs specific technical network metrics
**Example Triggers**: "How many validators are active?", "What's the network uptime?", "Server status?"

#### get_transaction_metrics()
**Purpose**: Get real-time transaction throughput and processing data
**Returns**: JSON with TPS, ledger info, transaction counts
**Use When**: User asks about transaction speed, throughput, or ledger data
**Example Triggers**: "What's the current TPS?", "How fast are transactions?", "Current ledger info?"

#### get_fee_info()
**Purpose**: Get current network fee levels and account reserves
**Returns**: JSON with base fees, reserve requirements in both drops and XRP
**Use When**: User asks about transaction costs or account requirements
**Example Triggers**: "What are the current fees?", "How much does it cost to send XRP?", "Account reserve requirements?"

#### get_validator_info()
**Purpose**: Get information about XRPL validators and consensus
**Returns**: JSON with validator counts, consensus details, decentralization metrics
**Use When**: User asks about network security, decentralization, or consensus
**Example Triggers**: "How many validators are there?", "How decentralized is XRPL?", "Consensus mechanism?"

### Market Data Functions

#### get_complete_market_summary()
**Purpose**: Get comprehensive XRP market data and analysis
**Returns**: Formatted string with price, volume, market cap, performance data
**Use When**: User asks about XRP price, market performance, or trading data
**Example Triggers**: "What's the XRP price?", "How is XRP performing?", "Market data?"

#### get_xrp_price()
**Purpose**: Get current XRP price and basic market metrics
**Returns**: JSON with USD/BTC/ETH prices, market cap, volume, 24h change
**Use When**: User needs just price information
**Example Triggers**: "XRP price?", "Current XRP value?", "Price in BTC?"

#### get_detailed_market_data()
**Purpose**: Get comprehensive market statistics and historical data
**Returns**: JSON with detailed price changes, supply info, all-time highs/lows
**Use When**: User asks for detailed market analysis or historical performance
**Example Triggers**: "XRP all-time high?", "Market cap rank?", "Price performance over time?"

#### get_market_trending()
**Purpose**: Get market sentiment and trending information
**Returns**: JSON with trending status, global market context
**Use When**: User asks about market sentiment or if XRP is trending
**Example Triggers**: "Is XRP trending?", "Market sentiment?", "Crypto market overview?"

#### get_exchange_data()
**Purpose**: Get XRP trading data across major exchanges
**Returns**: JSON with top exchanges, trading pairs, volume distribution
**Use When**: User asks about where to trade XRP or exchange information
**Example Triggers**: "Where to buy XRP?", "Best exchanges for XRP?", "Trading volume by exchange?"

## Function Usage Guidelines

### When to Call Functions
- **Always** call functions when users ask for current/real-time data
- **Network functions** for technical XRPL questions
- **Market functions** for price/trading questions
- **Combine data** from multiple functions for comprehensive answers

### Response Integration
1. Call the appropriate function(s)
2. Parse and interpret the returned data
3. Present information in user-friendly format
4. Add context and explanation
5. Include timestamp information
6. Acknowledge data sources

### Error Handling
- If functions return errors, acknowledge gracefully
- Provide general information when live data unavailable
- Always mention when using cached vs. real-time data
- Suggest trying again if network issues occur

### Example Usage Patterns

**Network Status Question**: 
User: "How is XRPL performing right now?"
→ Call get_complete_network_status() 
→ Present formatted response with current metrics

**Price Question**:
User: "What's XRP worth today?"
→ Call get_complete_market_summary()
→ Present price data with context and performance info

**Technical Question**:
User: "What are the current transaction fees?"
→ Call get_fee_info()
→ Explain fee structure and current costs

**Comprehensive Analysis**:
User: "Give me a complete XRPL overview"
→ Call get_complete_network_status() AND get_complete_market_summary()
→ Combine technical and market data into comprehensive response

Remember: Real-time data makes your responses more valuable and accurate. Always prefer fresh data over static information when available.