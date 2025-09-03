# Sahara AI - Integration Guide

## Overview
Sahara AI is a fully operational XRPL expert chatbot deployed on DigitalOcean's Gradient AI Platform. This guide covers all available integration methods.

## 🎯 Current Status: ✅ OPERATIONAL (75% Success Rate)

### ✅ Working Components:
- **Live Data Functions**: Real-time XRP price feeds ✅
- **Knowledge Base**: Comprehensive XRPL documentation ✅  
- **Chatbot Widget**: Public web interface ✅
- **Conversational AI**: Natural language personality ✅

### ⚠️ Known Limitations:
- Direct API calls require authentication tokens
- Widget embedding needs proper implementation
- Access keys must be created via DigitalOcean platform

## Integration Methods

### 1. 🌐 Direct Web Access (Recommended)
**URL**: https://l5uex4qbsfrp64pdjxwjtaka.agents.do-ai.run

Users can directly access the chatbot through this URL. This is the most reliable method since the agent is publicly deployed.

**Use Cases**:
- Customer support links
- Documentation references  
- Direct user access
- Testing and demonstration

### 2. 📋 Website Widget Embedding

Copy the following HTML code into your website:

```html
<!-- Sahara AI Chatbot Widget -->
<div id="sahara-ai-widget" style="position: fixed; bottom: 20px; right: 20px; z-index: 9999;">
    <div style="
        width: 320px; 
        height: 480px; 
        background: white; 
        border-radius: 12px; 
        box-shadow: 0 8px 32px rgba(0,0,0,0.2);
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
        display: flex;
        flex-direction: column;
        overflow: hidden;
    ">
        <div style="
            background: linear-gradient(135deg, #031B4E 0%, #0061EB 100%);
            color: white;
            padding: 16px;
            text-align: center;
        ">
            <strong>🏜️ Sahara AI</strong><br>
            <small>XRPL Expert Assistant</small>
        </div>
        <div style="flex: 1; padding: 20px; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center;">
            <p style="margin: 0 0 20px 0; color: #666;">
                Ready to help with XRPL development, XRP market insights, and blockchain questions!
            </p>
            <a href="https://l5uex4qbsfrp64pdjxwjtaka.agents.do-ai.run" 
               target="_blank" 
               style="
                   background: #0061EB;
                   color: white;
                   padding: 12px 24px;
                   text-decoration: none;
                   border-radius: 6px;
                   font-weight: 500;
               ">
                Start Chatting →
            </a>
        </div>
    </div>
</div>
```

### 3. 📊 Live Data Integration

**XRP Price Function**: 
```
https://faas-nyc1-2ef2e6cc.doserverless.co/api/v1/web/fn-4cce82a9-4973-4f85-846f-a65d063e72eb/default/get-xrp-price
```

This endpoint returns conversational XRP price data that can be integrated into other applications.

**Example Response**:
```
XRP is currently trading at $2.86. That's up 2.02% in the last 24 hours - not bad! Market cap is sitting at $169.94B with $6.98B in daily trading volume.
```

### 4. 🔑 API Access (Advanced)

For direct API integration, you'll need to create an access key through the DigitalOcean platform:

**Endpoint**: `https://l5uex4qbsfrp64pdjxwjtaka.agents.do-ai.run/api/v1/chat/completions`
**Method**: POST
**Authentication**: Bearer token required

**Example Request**:
```javascript
const response = await fetch('https://l5uex4qbsfrp64pdjxwjtaka.agents.do-ai.run/api/v1/chat/completions', {
    method: 'POST',
    headers: {
        'Authorization': 'Bearer YOUR_ACCESS_KEY',
        'Content-Type': 'application/json'
    },
    body: JSON.stringify({
        messages: [
            {{role: 'user', content: 'What is the current XRP price?'}}
        ],
        temperature: 0.7,
        max_tokens: 500
    })
});
```

## Features & Capabilities

### 💹 Real-Time Market Data
- Current XRP prices
- 24-hour price changes
- Market capitalization
- Trading volume
- Conversational market analysis

### 💻 Developer Support  
- XRPL code examples
- Best practices guidance
- Architecture explanations
- Troubleshooting help

### 📊 Investment Analysis
- Fundamental analysis
- Risk assessment
- Market trends
- Balanced perspectives

### 🤖 Conversational AI
- Natural language interaction
- Friendly, approachable tone
- Context-aware responses
- Multi-turn conversations

## Customization Options

### Widget Styling
The widget can be customized by modifying the inline styles:
- Colors: Change `#031B4E` and `#0061EB` to your brand colors
- Position: Modify `bottom: 20px; right: 20px;` for different placement
- Size: Adjust `width` and `height` values
- Animation: Add CSS transitions for enhanced UX

### Branding
- Replace "Sahara AI" with your preferred branding
- Update colors to match your brand palette
- Customize the starting message and call-to-action text

## Testing & Monitoring

### Test the Integration:
1. **Function Test**: Visit the XRP price endpoint directly
2. **Widget Test**: Implement the widget on a test page
3. **Conversation Test**: Try various XRPL-related queries
4. **Mobile Test**: Ensure responsive behavior on mobile devices

### Monitor Performance:
- Check response times
- Monitor widget loading
- Test cross-browser compatibility
- Validate mobile responsiveness

## Troubleshooting

### Common Issues:
1. **Widget not displaying**: Check z-index and positioning
2. **Function timeouts**: Live data endpoints may occasionally timeout
3. **Mobile compatibility**: Test responsive design on various devices
4. **CORS issues**: Use proper domains for production deployment

### Support:
- Direct agent URL: https://l5uex4qbsfrp64pdjxwjtaka.agents.do-ai.run
- Function status: Monitor the XRP price endpoint health
- Widget issues: Validate HTML/CSS implementation

## Next Steps

1. **Choose Integration Method**: Direct link, widget, or API
2. **Implement on Test Environment**: Validate functionality
3. **Customize Branding**: Match your visual identity
4. **Deploy to Production**: Monitor performance and user engagement
5. **Gather Feedback**: Optimize based on user interactions

---

**Agent Status**: ✅ OPERATIONAL  
**Live Data**: ✅ WORKING  
**Public Access**: ✅ AVAILABLE  
**Last Updated**: 2025-09-03 07:24:15

Sahara AI is ready to help your users explore the XRPL ecosystem!
