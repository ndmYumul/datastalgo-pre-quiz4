import React, { useState, useEffect, useRef } from 'react';
import './Chat.css';

function Chat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isTyping, setIsTyping] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isTyping]);

  useEffect(() => {
    setMessages([
      { sender: 'bot', text: "Hello there! I'm so happy to see you today. I'm your science and math teacher. What wonderful questions do you have for me?" }
    ]);
  }, []);

  // Helper function for the "wait" time
  const sleep = (ms) => new Promise(resolve => setTimeout(resolve, ms));

  const handleSend = async (text = input, attempt = 0) => {
    if (!text.trim()) return;

    // Only add the user message to the UI on the first attempt
    if (attempt === 0) {
      setMessages(prev => [...prev, { sender: 'user', text: text }]);
      setInput('');
    }
    
    setIsTyping(true);

    try {
      const response = await fetch('http://127.0.0.1:8000/api/chat/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: text })
      });

      const data = await response.json();

      // Handle 429 (Rate Limit) with Retries
      if (response.status === 429 && attempt < 3) {
        // Calculate wait time: 2s, 4s, 8s based on attempt
        const waitTime = Math.pow(2, attempt + 1) * 1000; 
        console.log(`Rate limited. Retrying in ${waitTime}ms...`);
        
        await sleep(waitTime);
        return handleSend(text, attempt + 1); // Recursive call for retry
      }

      if (response.status === 429 && attempt >= 3) {
        setMessages(prev => [...prev, { 
          sender: 'bot', 
          text: "I'm still a bit overwhelmed! Let's wait a full minute before we try again. 😊" 
        }]);
        return;
      }

      if (!response.ok) throw new Error(data.error || "Server Error");

      setMessages(prev => [...prev, { sender: 'bot', text: data.reply }]);

    } catch (error) {
      console.error("Connection error:", error);
      setMessages(prev => [...prev, { 
        sender: 'bot', 
        text: "I'm sorry, I'm having trouble connecting to the classroom right now." 
      }]);
    } finally {
      setIsTyping(false);
    }
  };

  const clearChat = () => {
    setMessages([{ sender: 'bot', text: "All clean! I'm ready for a brand new question!" }]);
  };

  return (
    <div className="chat-container">
      <div className="chat-header">
          <span>Teacher's Classroom</span>
          <button className="clear-btn" onClick={clearChat}>Reset</button>
      </div>
      <div className="messages-window">
        {messages.map((msg, i) => (
          <div key={i} className={`message ${msg.sender}`}>{msg.text}</div>
        ))}
        {isTyping && (
          <div className="message bot typing">
            <span>.</span><span>.</span><span>.</span>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>
      <div className="input-area">
        <input 
          value={input} 
          onChange={(e) => setInput(e.target.value)} 
          onKeyDown={(e) => e.key === 'Enter' && handleSend()}
          placeholder="Ask a science or math question!"
        />
        <button onClick={handleSend}>Ask</button>
      </div>
    </div>
  );
}

export default Chat;