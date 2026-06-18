import React, { useState } from 'react';
import { Send } from 'lucide-react';
import api from '../api/client';

const EndUserChat = () => {
  const [message, setMessage] = useState('');
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const handleSendMessage = async (e) => {
    e.preventDefault();
    if (!message.trim()) return;

    setLoading(true);
    try {
      const response = await api.post('/chatbot/send-message', {
        message: message,
      });

      setMessages([
        ...messages,
        {
          role: 'user',
          content: message,
        },
        {
          role: 'bot',
          content: response.data.bot_response,
        },
      ]);

      setMessage('');
    } catch (error) {
      console.error('Error sending message:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
      {/* Chat Area */}
      <div className="lg:col-span-2 bg-white rounded-lg shadow-lg p-6">
        <h2 className="text-2xl font-bold mb-4 text-gray-800">Chat with AI Assistant</h2>
        
        <div className="bg-gray-50 rounded-lg p-4 h-96 overflow-y-auto mb-4 border border-gray-200">
          {messages.length === 0 ? (
            <p className="text-gray-500 text-center mt-20">Start a conversation...</p>
          ) : (
            <div className="space-y-4">
              {messages.map((msg, idx) => (
                <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                  <div
                    className={`max-w-xs px-4 py-2 rounded-lg ${
                      msg.role === 'user'
                        ? 'bg-blue-600 text-white'
                        : 'bg-gray-200 text-gray-800'
                    }`}
                  >
                    {msg.content}
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        <form onSubmit={handleSendMessage} className="flex gap-2">
          <input
            type="text"
            value={message}
            onChange={(e) => setMessage(e.target.value)}
            placeholder="Type your message..."
            className="flex-1 px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500"
            disabled={loading}
          />
          <button
            type="submit"
            disabled={loading}
            className="bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white px-6 py-2 rounded-lg flex items-center gap-2 transition"
          >
            <Send size={18} />
            Send
          </button>
        </form>
      </div>

      {/* Sidebar Info */}
      <div className="bg-white rounded-lg shadow-lg p-6">
        <h3 className="text-xl font-bold mb-4 text-gray-800">Quick Tips</h3>
        <ul className="space-y-3 text-sm text-gray-600">
          <li>✓ Ask questions about documentation</li>
          <li>✓ Get instant AI-powered responses</li>
          <li>✓ Browse your conversation history</li>
          <li>✓ Rate responses for improvement</li>
        </ul>
      </div>
    </div>
  );
};

export default EndUserChat;
