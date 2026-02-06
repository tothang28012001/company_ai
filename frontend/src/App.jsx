import React, { useState, useRef, useEffect } from 'react';
import ChatBox from './components/ChatBox';
import Message from './components/Message';
import { sendMessage } from './services/api';

function App() {
  // Initial welcome message
  const [messages, setMessages] = useState([
    {
      role: 'ai',
      content: 'Hello! I am your internal assistant. I can answer questions about company policies and documents. What do you need help with?',
      sources: []
    }
  ]);
  
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const messagesEndRef = useRef(null);

  // Auto-scroll to bottom when messages change
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (query) => {
    setError(null);
    setIsLoading(true);

    // 1. Add User Message immediately
    const userMsg = { role: 'user', content: query };
    setMessages((prev) => [...prev, userMsg]);

    try {
      // 2. Call API
      const data = await sendMessage(query);

      // 3. Add AI Response
      const aiMsg = {
        role: 'ai',
        content: data.answer,
        sources: data.sources || []
      };
      setMessages((prev) => [...prev, aiMsg]);

    } catch (err) {
      setError("Failed to reach the AI. Please ensure the backend server is running.");
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="app-container">
      <div className="chat-interface">
        <header>
          <h1>EA Sports Internal AI</h1>
          <span className="badge">CONFIDENTIAL</span>
        </header>

        <div className="messages-list">
          {messages.map((msg, index) => (
            <Message 
              key={index} 
              role={msg.role} 
              content={msg.content} 
              sources={msg.sources} 
            />
          ))}
          {error && <div className="error-msg">{error}</div>}
          <div ref={messagesEndRef} />
        </div>

        <ChatBox onSend={handleSendMessage} isLoading={isLoading} />
      </div>
    </div>
  );
}

export default App;