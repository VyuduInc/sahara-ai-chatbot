/**
 * Sahara AI Enhanced Chatbot Widget
 * Embeddable widget for websites
 * Powered by DigitalOcean AI Platform
 */

(function() {
    'use strict';

    // Configuration
    const SAHARA_AI_CONFIG = {
        agentUrl: 'https://l5uex4qbsfrp64pdjxwjtaka.agents.do-ai.run',
        xrpPriceApi: 'https://faas-nyc1-2ef2e6cc.doserverless.co/api/v1/web/fn-4cce82a9-4973-4f85-846f-a65d063e72eb/default/get-xrp-price',
        title: '🏜️ Sahara AI Enhanced',
        subtitle: 'XRPL & Blockchain Expert',
        primaryColor: '#031B4E',
        accentColor: '#0061EB'
    };

    // Create widget container
    function createWidget() {
        const widgetContainer = document.createElement('div');
        widgetContainer.id = 'sahara-ai-widget-container';
        widgetContainer.style.cssText = `
            position: fixed;
            bottom: 20px;
            right: 20px;
            z-index: 999999;
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        `;

        // Widget toggle button
        const toggleButton = document.createElement('div');
        toggleButton.id = 'sahara-ai-toggle';
        toggleButton.style.cssText = `
            width: 60px;
            height: 60px;
            background: linear-gradient(135deg, ${SAHARA_AI_CONFIG.primaryColor} 0%, ${SAHARA_AI_CONFIG.accentColor} 100%);
            border-radius: 50%;
            cursor: pointer;
            display: flex;
            align-items: center;
            justify-content: center;
            box-shadow: 0 4px 16px rgba(0,0,0,0.2);
            transition: transform 0.3s, box-shadow 0.3s;
            color: white;
            font-size: 24px;
        `;
        toggleButton.innerHTML = '🏜️';
        toggleButton.title = 'Chat with Sahara AI';

        // Hover effects
        toggleButton.addEventListener('mouseenter', () => {
            toggleButton.style.transform = 'scale(1.1)';
            toggleButton.style.boxShadow = '0 8px 24px rgba(0,0,0,0.3)';
        });

        toggleButton.addEventListener('mouseleave', () => {
            toggleButton.style.transform = 'scale(1)';
            toggleButton.style.boxShadow = '0 4px 16px rgba(0,0,0,0.2)';
        });

        // Chat window
        const chatWindow = document.createElement('div');
        chatWindow.id = 'sahara-ai-chat-window';
        chatWindow.style.cssText = `
            position: absolute;
            bottom: 80px;
            right: 0;
            width: 380px;
            height: 600px;
            background: white;
            border-radius: 16px;
            box-shadow: 0 16px 64px rgba(0,0,0,0.15);
            display: none;
            flex-direction: column;
            overflow: hidden;
            border: 2px solid ${SAHARA_AI_CONFIG.accentColor};
        `;

        // Chat header
        const chatHeader = document.createElement('div');
        chatHeader.style.cssText = `
            background: linear-gradient(135deg, ${SAHARA_AI_CONFIG.primaryColor} 0%, ${SAHARA_AI_CONFIG.accentColor} 100%);
            color: white;
            padding: 16px;
            display: flex;
            align-items: center;
            justify-content: between;
        `;

        const headerContent = document.createElement('div');
        headerContent.style.cssText = `
            flex: 1;
            text-align: center;
        `;
        headerContent.innerHTML = `
            <div style="font-weight: 600; font-size: 16px;">${SAHARA_AI_CONFIG.title}</div>
            <div style="font-size: 12px; opacity: 0.9; margin-top: 4px;">${SAHARA_AI_CONFIG.subtitle}</div>
            <div style="font-size: 10px; opacity: 0.8; margin-top: 4px;">
                <span style="display: inline-block; width: 6px; height: 6px; background: #4CAF50; border-radius: 50%; margin-right: 4px;"></span>
                Live & Enhanced
            </div>
        `;

        const closeButton = document.createElement('button');
        closeButton.style.cssText = `
            background: none;
            border: none;
            color: white;
            font-size: 18px;
            cursor: pointer;
            padding: 4px;
            border-radius: 4px;
            transition: background 0.3s;
        `;
        closeButton.innerHTML = '✕';
        closeButton.title = 'Close chat';
        closeButton.addEventListener('click', toggleChat);
        closeButton.addEventListener('mouseenter', () => {
            closeButton.style.background = 'rgba(255,255,255,0.2)';
        });
        closeButton.addEventListener('mouseleave', () => {
            closeButton.style.background = 'none';
        });

        chatHeader.appendChild(headerContent);
        chatHeader.appendChild(closeButton);

        // Chat content area
        const chatContent = document.createElement('div');
        chatContent.style.cssText = `
            flex: 1;
            display: flex;
            flex-direction: column;
            padding: 20px;
            background: #f8f9fa;
        `;

        const welcomeMessage = document.createElement('div');
        welcomeMessage.style.cssText = `
            background: white;
            padding: 16px;
            border-radius: 12px;
            border: 1px solid #e1e5e9;
            margin-bottom: 16px;
            line-height: 1.4;
            font-size: 14px;
        `;
        welcomeMessage.innerHTML = `
            <strong>Welcome to Enhanced Sahara AI!</strong><br><br>
            I'm your comprehensive blockchain expert with deep XRPL knowledge. I can help with:<br><br>
            💹 <strong>Live Market Data</strong> - XRP prices & trends<br>
            🏗️ <strong>XRPL Ecosystem</strong> - Technical insights<br>
            🌉 <strong>Cross-Chain</strong> - Bridges & interoperability<br>
            💰 <strong>DeFi Analysis</strong> - AMMs, protocols, strategies<br>
            💻 <strong>Development</strong> - Code examples & guides<br><br>
            <em>Powered by DigitalOcean AI Platform</em>
        `;

        const quickActions = document.createElement('div');
        quickActions.style.cssText = `
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 8px;
            margin-bottom: 16px;
        `;

        const actions = [
            { text: '💹 XRP Price', query: 'What is the current XRP price and market sentiment?' },
            { text: '🔄 DeFi Guide', query: 'Explain XRPL DeFi and how it compares to Ethereum' },
            { text: '🌉 Cross-Chain', query: 'How do cross-chain bridges work with XRPL?' },
            { text: '⚖️ Regulations', query: 'Latest regulatory updates affecting XRP and XRPL' }
        ];

        actions.forEach(action => {
            const button = document.createElement('button');
            button.style.cssText = `
                background: white;
                border: 1px solid ${SAHARA_AI_CONFIG.accentColor};
                color: ${SAHARA_AI_CONFIG.accentColor};
                padding: 8px 12px;
                border-radius: 8px;
                cursor: pointer;
                font-size: 12px;
                transition: all 0.3s;
                text-align: center;
            `;
            button.textContent = action.text;
            button.addEventListener('click', () => startChatWithQuery(action.query));
            button.addEventListener('mouseenter', () => {
                button.style.background = SAHARA_AI_CONFIG.accentColor;
                button.style.color = 'white';
            });
            button.addEventListener('mouseleave', () => {
                button.style.background = 'white';
                button.style.color = SAHARA_AI_CONFIG.accentColor;
            });
            quickActions.appendChild(button);
        });

        const fullChatButton = document.createElement('button');
        fullChatButton.style.cssText = `
            background: ${SAHARA_AI_CONFIG.accentColor};
            color: white;
            border: none;
            padding: 12px 16px;
            border-radius: 8px;
            cursor: pointer;
            font-weight: 500;
            font-size: 14px;
            transition: background 0.3s;
            width: 100%;
        `;
        fullChatButton.textContent = 'Open Full Chat Interface →';
        fullChatButton.addEventListener('click', () => {
            window.open(SAHARA_AI_CONFIG.agentUrl, '_blank', 'width=900,height=700');
        });
        fullChatButton.addEventListener('mouseenter', () => {
            fullChatButton.style.background = '#0056d6';
        });
        fullChatButton.addEventListener('mouseleave', () => {
            fullChatButton.style.background = SAHARA_AI_CONFIG.accentColor;
        });

        // Live price display
        const priceDisplay = document.createElement('div');
        priceDisplay.id = 'sahara-price-display';
        priceDisplay.style.cssText = `
            background: #e8f5e8;
            border: 1px solid #4caf50;
            border-radius: 8px;
            padding: 12px;
            margin: 16px 0;
            text-align: center;
            font-size: 12px;
        `;
        priceDisplay.innerHTML = '💹 Loading live XRP data...';

        // Footer
        const footer = document.createElement('div');
        footer.style.cssText = `
            text-align: center;
            padding: 12px;
            font-size: 10px;
            color: #666;
            background: #f0f0f0;
            border-top: 1px solid #e1e5e9;
        `;
        footer.innerHTML = 'Powered by DigitalOcean AI Platform';

        // Assemble chat content
        chatContent.appendChild(welcomeMessage);
        chatContent.appendChild(quickActions);
        chatContent.appendChild(priceDisplay);
        chatContent.appendChild(fullChatButton);

        // Assemble chat window
        chatWindow.appendChild(chatHeader);
        chatWindow.appendChild(chatContent);
        chatWindow.appendChild(footer);

        // Assemble widget
        widgetContainer.appendChild(toggleButton);
        widgetContainer.appendChild(chatWindow);

        // Event listeners
        toggleButton.addEventListener('click', toggleChat);

        return widgetContainer;
    }

    let isOpen = false;

    function toggleChat() {
        const chatWindow = document.getElementById('sahara-ai-chat-window');
        const toggleButton = document.getElementById('sahara-ai-toggle');
        
        if (isOpen) {
            chatWindow.style.display = 'none';
            toggleButton.innerHTML = '🏜️';
            isOpen = false;
        } else {
            chatWindow.style.display = 'flex';
            toggleButton.innerHTML = '📝';
            isOpen = true;
            loadLivePrice();
        }
    }

    async function loadLivePrice() {
        const priceDisplay = document.getElementById('sahara-price-display');
        try {
            const response = await fetch(SAHARA_AI_CONFIG.xrpPriceApi);
            const priceData = await response.text();
            priceDisplay.innerHTML = `💹 <strong>Live XRP Data:</strong><br>${priceData}`;
        } catch (error) {
            priceDisplay.innerHTML = '💹 <strong>XRP Data:</strong> Loading...';
        }
    }

    function startChatWithQuery(query) {
        // Open full chat interface with pre-filled query
        const encodedQuery = encodeURIComponent(query);
        window.open(`${SAHARA_AI_CONFIG.agentUrl}?q=${encodedQuery}`, '_blank', 'width=900,height=700');
    }

    // Initialize widget when DOM is ready
    function init() {
        if (document.getElementById('sahara-ai-widget-container')) {
            return; // Already initialized
        }

        const widget = createWidget();
        document.body.appendChild(widget);

        // Add mobile-friendly styles
        const style = document.createElement('style');
        style.textContent = `
            @media (max-width: 768px) {
                #sahara-ai-widget-container {
                    bottom: 10px !important;
                    right: 10px !important;
                }
                
                #sahara-ai-chat-window {
                    width: 320px !important;
                    height: 500px !important;
                }
            }
            
            @media (max-width: 480px) {
                #sahara-ai-chat-window {
                    width: calc(100vw - 40px) !important;
                    right: -10px !important;
                }
            }
        `;
        document.head.appendChild(style);

        console.log('🏜️ Sahara AI Enhanced Widget loaded successfully!');
    }

    // Auto-initialize when script loads
    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

    // Expose global functions for customization
    window.SaharaAI = {
        toggle: toggleChat,
        loadPrice: loadLivePrice,
        startChat: startChatWithQuery
    };

})();