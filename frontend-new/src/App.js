import React, { useState, useRef, useEffect } from 'react';
import './styles/App.css';

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [connectionStatus, setConnectionStatus] = useState('checking');
  const [expandedSources, setExpandedSources] = useState({}); // Track which message sources are expanded
  const messagesEndRef = useRef(null);
  const chatContentRef = useRef(null);
  const inputRef = useRef(null);

  // Toggle sources visibility for a specific message
  const toggleSources = (messageIndex) => {
    setExpandedSources(prev => ({
      ...prev,
      [messageIndex]: !prev[messageIndex]
    }));
  };

  // Check backend connection on load
  useEffect(() => {
    const checkConnection = async () => {
      try {
        const response = await fetch('http://localhost:8000/health');
        if (response.ok) {
          setConnectionStatus('connected');
        } else {
          setConnectionStatus('error');
        }
      } catch (error) {
        setConnectionStatus('error');
      }
    };
    checkConnection();
  }, []);

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    if (chatContentRef.current) {
      chatContentRef.current.scrollTop = chatContentRef.current.scrollHeight;
    }
  }, [messages, isLoading]);

  const handleSend = async () => {
    if (!input.trim() || isLoading) return;

    const userMessage = input.trim();
    setInput('');
    
    // Add user message
    const newUserMessage = { role: 'user', content: userMessage };
    setMessages(prev => [...prev, newUserMessage]);
    setIsLoading(true);

    try {
      // Build conversation history for context
      const conversationHistory = messages.map(msg => ({
        role: msg.role === 'user' ? 'user' : 'assistant',
        content: msg.content
      }));

      const response = await fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          message: userMessage,
          conversation_history: conversationHistory
        }),
      });

      const data = await response.json();
      
      // Extract sources from response
      let sources = data.sources || [];
      
      // Add assistant response with sources
      setMessages(prev => [...prev, { 
        role: 'assistant', 
        content: data.message || data.response || 'Sorry, I could not process that request.',
        sources: sources
      }]);
    } catch (error) {
      console.error('Error:', error);
      setMessages(prev => [...prev, { 
        role: 'assistant', 
        content: 'Sorry, there was an error connecting to the server. Please make sure the backend is running on port 8000.',
        sources: []
      }]);
    } finally {
      setIsLoading(false);
      inputRef.current?.focus();
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const handleExampleClick = (text) => {
    setInput(text);
    inputRef.current?.focus();
  };

  const featureCards = [
    { icon: '🔍', title: 'Verify Tips', desc: 'Check if tips from WhatsApp are real' },
    { icon: '📊', title: 'Stock Analysis', desc: 'Technical & fundamental analysis' },
    { icon: '💡', title: 'Smart Advice', desc: 'Personalized recommendations' },
    { icon: '📈', title: 'Market Data', desc: 'Live prices & indicators' },
    { icon: '🎯', title: 'Price Targets', desc: 'Support, resistance & targets' },
    { icon: '📚', title: 'Learn Finance', desc: 'Terms explained simply' },
  ];

  const quickButtons = [
    'Analyze TCS stock',
    'Is Suzlon ₹200 tip real?',
    'Best stocks under ₹500',
    'What is RSI indicator?',
  ];

  // Format message content with basic markdown-like parsing
  const formatMessage = (content) => {
    if (!content) return '';
    
    // Split by double newlines for paragraphs
    const paragraphs = content.split(/\n\n+/);
    
    return paragraphs.map((para, i) => {
      // Check if it's a list item
      if (para.includes('\n- ') || para.startsWith('- ')) {
        const items = para.split('\n').filter(line => line.trim());
        return (
          <ul key={i} className="message-list">
            {items.map((item, j) => (
              <li key={j}>{item.replace(/^- /, '')}</li>
            ))}
          </ul>
        );
      }
      
      // Check for bold text
      const formattedPara = para.split(/\*\*(.*?)\*\*/g).map((part, j) => {
        if (j % 2 === 1) {
          return <strong key={j}>{part}</strong>;
        }
        return part;
      });
      
      return <p key={i} className="message-para">{formattedPara}</p>;
    });
  };

  return (
    <div className="app">
      {/* Header */}
      <header className="header">
        <div className="logo">
          <div className="logo-text"><span>FINBOT</span></div>
        </div>
        <div className="header-right">
          <div className={`status ${connectionStatus}`}>
            <div className="status-dot"></div>
            {connectionStatus === 'connected' ? 'Connected' : 
             connectionStatus === 'error' ? 'Offline' : 'Checking...'}
          </div>
        </div>
      </header>

      {/* Main Layout */}
      <main className="main">
        {/* Chat Section */}
        <section className="chat-section">
          <div className="chat-content" ref={chatContentRef}>
            {messages.length === 0 ? (
              <div className="welcome">
                <h1 className="welcome-title">The Financial Robo Adviser</h1>
                <p className="welcome-subtitle">Your intelligent assistant for Indian stock market analysis</p>

                <div className="features-grid">
                  {featureCards.map((card, index) => (
                    <div key={index} className="feature-card" onClick={() => handleExampleClick(
                      index === 0 ? 'Is the tip about Suzlon hitting ₹200 real?' :
                      index === 1 ? 'Give me technical analysis of TCS' :
                      index === 2 ? 'I have 2 lakhs to invest, what should I buy?' :
                      index === 3 ? 'What is the current price of Reliance?' :
                      index === 4 ? 'What are support and resistance levels for HDFC Bank?' :
                      'What is P/E ratio? Explain simply'
                    )}>
                      <div className="feature-icon">{card.icon}</div>
                      <div className="feature-title">{card.title}</div>
                      <div className="feature-desc">{card.desc}</div>
                    </div>
                  ))}
                </div>
              </div>
            ) : (
              <div className="messages-container">
                {messages.map((message, index) => (
                  <div key={index} className={`message ${message.role}`}>
                    <div className="message-bubble">
                      {message.role === 'assistant' ? (
                        <div className="ai-response">
                          {formatMessage(message.content)}
                          
                          {/* Sources Section - Collapsible */}
                          {message.sources && message.sources.length > 0 && (
                            <div className="sources-section">
                              <button 
                                className={`sources-toggle ${expandedSources[index] ? 'expanded' : ''}`}
                                onClick={() => toggleSources(index)}
                              >
                                <span className="sources-toggle-icon">{expandedSources[index] ? '▼' : '▶'}</span>
                                <span>📚 View Sources ({message.sources.length})</span>
                              </button>
                              {expandedSources[index] && (
                                <div className="sources-list">
                                  {message.sources.map((source, i) => (
                                    <a 
                                      key={i} 
                                      href={source.url} 
                                      target="_blank" 
                                      rel="noopener noreferrer"
                                      className="source-link"
                                    >
                                      <span className="source-icon">🔗</span>
                                      <span className="source-text">{source.title || source.url}</span>
                                    </a>
                                  ))}
                                </div>
                              )}
                            </div>
                          )}
                        </div>
                      ) : (
                        message.content
                      )}
                    </div>
                  </div>
                ))}
                
                {isLoading && (
                  <div className="message assistant">
                    <div className="message-bubble">
                      <div className="typing-indicator">
                        <span></span>
                        <span></span>
                        <span></span>
                      </div>
                    </div>
                  </div>
                )}
                
                <div ref={messagesEndRef} />
              </div>
            )}
          </div>

          {/* Input Area */}
          <div className="chat-input-area">
            <div className="input-wrapper">
              <input
                ref={inputRef}
                type="text"
                className="chat-input"
                placeholder="Ask about any Indian stock..."
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyPress={handleKeyPress}
                disabled={isLoading}
              />
              <button 
                className="send-btn" 
                onClick={handleSend}
                disabled={isLoading || !input.trim()}
              >
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
                  <line x1="22" y1="2" x2="11" y2="13"></line>
                  <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
                </svg>
              </button>
            </div>
          </div>
        </section>

        {/* Sidebar */}
        <aside className="sidebar">
          <div className="sidebar-card">
            <div className="sidebar-title">⚡ Try Asking</div>
            {quickButtons.map((text, index) => (
              <button 
                key={index}
                className="quick-btn"
                onClick={() => handleExampleClick(text)}
              >
                {text}
              </button>
            ))}
          </div>

          <div className="sidebar-card">
            <div className="sidebar-title">📖 Capabilities</div>
            <div className="info-item">
              <strong>Real-time Data</strong> <span>— Live stock prices</span>
            </div>
            <div className="info-item">
              <strong>Technical Analysis</strong> <span>— RSI, MACD, Bollinger</span>
            </div>
            <div className="info-item">
              <strong>Scam Detection</strong> <span>— Verify fake tips</span>
            </div>
            <div className="info-item">
              <strong>AI Insights</strong> <span>— Smart recommendations</span>
            </div>
          </div>

          <div className="sidebar-card disclaimer-card">
            <div className="sidebar-title">⚠️ Disclaimer</div>
            <p className="disclaimer-text">
              Educational purposes only. Not SEBI registered. Do your own research before investing.
            </p>
          </div>
        </aside>
      </main>
    </div>
  );
}

export default App;
