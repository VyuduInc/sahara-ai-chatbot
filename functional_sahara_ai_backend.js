/**
 * Functional Sahara AI Backend
 * This is a Node.js/Express server that acts as a proxy to your DigitalOcean agent
 * It handles authentication and provides a simple API for your frontend
 */

const express = require('express');
const cors = require('cors');
const fetch = require('node-fetch');
const app = express();

// Configuration
const config = {
    AGENT_ENDPOINT: 'https://l5uex4qbsfrp64pdjxwjtaka.agents.do-ai.run',
    AGENT_ACCESS_KEY: process.env.SAHARA_AI_ACCESS_KEY || 'YOUR_AGENT_ACCESS_KEY_HERE', // Set this!
    PORT: process.env.PORT || 8080
};

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static('public')); // Serve static files

// Health check endpoint
app.get('/api/health', (req, res) => {
    res.json({ 
        status: 'ok', 
        message: 'Sahara AI Backend is running',
        agent_endpoint: config.AGENT_ENDPOINT
    });
});

// Chat endpoint - proxies requests to DigitalOcean agent
app.post('/api/chat', async (req, res) => {
    try {
        const { message, conversation_history = [] } = req.body;

        if (!message || message.trim() === '') {
            return res.status(400).json({ error: 'Message is required' });
        }

        // Check if access key is configured
        if (!config.AGENT_ACCESS_KEY || config.AGENT_ACCESS_KEY === 'YOUR_AGENT_ACCESS_KEY_HERE') {
            return res.status(500).json({ 
                error: 'Agent access key not configured. Please set SAHARA_AI_ACCESS_KEY environment variable.' 
            });
        }

        // Build messages array for the agent (ensure proper format)
        const messages = conversation_history.length > 0 
            ? [...conversation_history, { role: 'user', content: message }]
            : [{ role: 'user', content: message }];

        // Call the actual DigitalOcean agent
        const response = await fetch(`${config.AGENT_ENDPOINT}/api/v1/chat/completions`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${config.AGENT_ACCESS_KEY}`
            },
            body: JSON.stringify({
                messages: messages,
                temperature: 0.7,
                max_tokens: 800
            })
        });

        if (!response.ok) {
            const errorText = await response.text();
            console.error('Agent API Error:', response.status, errorText);
            
            if (response.status === 401 || response.status === 403) {
                return res.status(401).json({ 
                    error: 'Authentication failed. Please check your agent access key.' 
                });
            }
            
            return res.status(response.status).json({ 
                error: `Agent API error: ${response.status}` 
            });
        }

        const data = await response.json();
        
        // Extract the response content (DigitalOcean API format)
        const aiResponse = data.choices?.[0]?.message?.content || 'I apologize, but I couldn\'t generate a response.';
        const functionsUsed = data.functions?.called_functions || [];
        
        res.json({
            response: aiResponse,
            functions_used: functionsUsed,
            conversation_id: data.id,
            usage: data.usage
        });

    } catch (error) {
        console.error('Chat endpoint error:', error);
        res.status(500).json({ 
            error: 'Internal server error',
            message: error.message 
        });
    }
});

// XRP Price endpoint (using the working DigitalOcean function)
app.get('/api/xrp-price', async (req, res) => {
    try {
        const response = await fetch('https://faas-nyc1-2ef2e6cc.doserverless.co/api/v1/web/fn-4cce82a9-4973-4f85-846f-a65d063e72eb/default/get-xrp-price');
        const priceData = await response.text();
        
        res.json({
            success: true,
            data: priceData,
            timestamp: new Date().toISOString()
        });
    } catch (error) {
        console.error('XRP price error:', error);
        res.status(500).json({ 
            error: 'Failed to fetch XRP price',
            message: error.message 
        });
    }
});

// Agent info endpoint
app.get('/api/agent-info', (req, res) => {
    res.json({
        name: 'Sahara AI Enhanced',
        description: 'XRPL & Blockchain Expert',
        capabilities: [
            'Live XRP market data',
            'XRPL technical analysis', 
            'Cross-chain bridge insights',
            'DeFi protocol analysis',
            'Regulatory intelligence',
            'Development guidance',
            'Blockchain comparisons'
        ],
        version: '2.0.0',
        powered_by: 'DigitalOcean AI Platform'
    });
});

// Error handling middleware
app.use((err, req, res, next) => {
    console.error('Unhandled error:', err);
    res.status(500).json({ 
        error: 'Internal server error',
        message: process.env.NODE_ENV === 'development' ? err.message : 'Something went wrong'
    });
});

// Start server
app.listen(config.PORT, () => {
    console.log(`🏜️  Sahara AI Backend running on port ${config.PORT}`);
    console.log(`🔗 Agent Endpoint: ${config.AGENT_ENDPOINT}`);
    console.log(`🔑 Access Key: ${config.AGENT_ACCESS_KEY ? '✓ Configured' : '❌ Not configured'}`);
    console.log(`📊 Health Check: http://localhost:${config.PORT}/api/health`);
});

module.exports = app;