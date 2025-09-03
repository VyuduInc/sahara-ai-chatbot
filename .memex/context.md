# XRPL Expert Chatbot (Sahara AI) - Project Rules

## Project Overview
This project creates "Sahara AI" - a comprehensive XRPL expert chatbot deployed on DigitalOcean's Gradient AI Platform. The bot combines real-time network data, market intelligence, and extensive XRPL knowledge to provide conversational guidance for both developers and investors.

## Architecture Patterns

### Multi-Component AI System
- **AI Agent**: Core conversational interface with personality and expertise
- **Knowledge Base**: Comprehensive XRPL documentation (3 markdown files)
- **Real-Time Functions**: Python functions for live data (network stats, market prices)
- **Embedding System**: Public API endpoints + HTML widget for website integration

### DigitalOcean Gradient AI Platform Conventions
- **Agent Creation**: Always use conversational system prompts, not corporate/robotic tone
- **Knowledge Bases**: Upload markdown files, ensure indexing completes before testing
- **Function Routes**: Connect external APIs through DigitalOcean Functions service
- **Public Deployment**: Set visibility to public for widget embedding without API keys

## Technical Implementation Details

### Core Components
- **Agent UUID**: `4fb4fe4a-8825-11f0-b074-4e013e2ddde4`
- **Agent URL**: `https://l5uex4qbsfrp64pdjxwjtaka.agents.do-ai.run`
- **Function Namespace**: `sahara-data`
- **Knowledge Base**: `xrpl-guide` (XRPL overview, developer guide, investment analysis)

### Real-Time Data Functions
- **get-xrp-price**: Fetches live XRP market data from CoinGecko API
- **Function URL**: `https://faas-nyc1-2ef2e6cc.doserverless.co/api/v1/web/fn-4cce82a9-4973-4f85-846f-a65d063e72eb/default/get-xrp-price`
- **Response Format**: Conversational strings ready for direct chat use

### Knowledge Base Structure
- **xrpl_overview.md**: Complete XRPL technology, architecture, and ecosystem overview
- **developer_guide.md**: Programming tutorials with working code examples in multiple languages
- **investment_analysis.md**: Market analysis, fundamentals, and risk assessment

## AI Personality & Communication Standards

### "Sahara AI" Personality
- **Tone**: Friendly, knowledgeable, conversational (like a tech-savvy friend)
- **Style**: Natural language, contractions, relatable explanations
- **Approach**: Educational and empowering, not preachy or robotic
- **Disclaimers**: Always include appropriate risk warnings for investment topics

### Function Calling Patterns
- **Price Queries**: Must trigger `get_xrp_price` function for real-time data
- **Network Questions**: Should use live network functions when available
- **Code Examples**: Provide working, tested code with error handling
- **Investment Topics**: Balance opportunities with risks, always include disclaimers

## Deployment & Integration Patterns

### Public Access Configuration
- **Endpoint Visibility**: Public (no API key required for basic chat)
- **Embedding Method**: HTML widget with simple copy/paste code
- **API Integration**: RESTful endpoints for custom applications
- **Testing Method**: Use DigitalOcean Playground tab for function testing

### API Integration Standards
- **Authentication**: Use DigitalOcean API tokens for management operations
- **Function Testing**: Test functions individually before connecting to agent
- **Schema Definitions**: Use proper OpenAPI schemas for input/output
- **Error Handling**: Graceful fallbacks when external APIs unavailable

## Development Workflow

### Agent Updates
1. **System Prompt Changes**: Update personality and function calling instructions
2. **Knowledge Base Updates**: Re-index after adding/modifying documentation
3. **Function Integration**: Test functions independently before connecting
4. **Deployment Testing**: Use Playground tab to verify all components work

### Quality Assurance Standards
- **Real-Time Data**: Verify functions return current, accurate information
- **Conversational Quality**: Responses should feel natural and helpful
- **Technical Accuracy**: Code examples must be working and current
- **Comprehensive Coverage**: Address both developer and investor use cases

## Troubleshooting Common Issues

### Function Calling Problems
- **Not Calling Functions**: Update system prompt with explicit function calling instructions
- **API Authentication**: Use proper DigitalOcean API tokens and agent access keys
- **Function Failures**: Test function URLs independently before debugging agent integration

### Knowledge Base Issues
- **Outdated Responses**: Check knowledge base indexing status and re-index if needed
- **Missing Information**: Add missing content and wait for indexing to complete
- **Retrieval Problems**: Verify knowledge base is properly attached to agent

## Success Metrics
- **Real-Time Data**: Functions provide current XRP prices and network stats
- **Conversational Quality**: Responses feel natural and educational
- **Technical Accuracy**: Code examples work and follow best practices
- **Embedding Success**: Widget integrates seamlessly into websites
- **Comprehensive Expertise**: Handles both technical and investment questions effectively

This project demonstrates advanced AI agent development with real-time data integration, conversational AI, and production deployment capabilities.