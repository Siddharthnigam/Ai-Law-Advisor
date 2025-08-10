import React, { useState, useEffect, useRef } from 'react';
import { legalService } from '../services/legal';
import { Send, Bot, User, Clock } from 'lucide-react';

const ChatBot = () => {
  const [messages, setMessages] = useState([]);
  const [inputMessage, setInputMessage] = useState('');
  const [loading, setLoading] = useState(false);
  const messagesEndRef = useRef(null);

  useEffect(() => {
    // Load chat history on component mount
    loadChatHistory();
    // Add welcome message
    setMessages([{
      id: 1,
      type: 'bot',
      content: 'Hello! I\'m your legal advice assistant. You can ask me any legal question and I\'ll provide guidance based on your situation. What legal issue would you like help with today?',
      timestamp: new Date()
    }]);
  }, []);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const loadChatHistory = async () => {
    try {
      const response = await legalService.getUserQueries();
      const queries = response.results || response; // Handle paginated or direct array
      const chatMessages = [];
      
      if (Array.isArray(queries)) {
        queries.forEach((query, index) => {
        // Add user message
        chatMessages.push({
          id: `user-${query.id}-${Date.now()}-${index}`,
          type: 'user',
          content: query.description,
          title: query.title,
          timestamp: new Date(query.created_at),
          queryId: query.id
        });
        
        // Add bot response (if advice exists)
        if (query.advice) {
          chatMessages.push({
            id: `bot-${query.id}-${Date.now()}-${index}`,
            type: 'bot',
            content: query.advice.summary,
            detailed_advice: query.advice.detailed_advice,
            possible_outcomes: query.advice.possible_outcomes,
            recommended_actions: query.advice.recommended_actions,
            clarifying_questions: query.advice.clarifying_questions || [],
            timestamp: new Date(query.created_at),
            queryId: query.id
          });
        }
        });
      }
      
      if (chatMessages.length > 0) {
        setMessages(prev => [...prev, ...chatMessages]);
      }
    } catch (error) {
      console.error('Failed to load chat history:', error);
    }
  };

  const handleSendMessage = async () => {
    if (!inputMessage.trim() || loading) return;

    const userMessage = {
      id: `user-new-${Date.now()}-${Math.random()}`,
      type: 'user',
      content: inputMessage,
      timestamp: new Date()
    };

    setMessages(prev => [...prev, userMessage]);
    setInputMessage('');
    setLoading(true);

    try {
      // Ensure minimum length for description
      const description = inputMessage.length < 50 ? 
        inputMessage + ' ' + 'Please provide detailed legal guidance for this situation.' : 
        inputMessage;
        
      const response = await legalService.submitQuery({
        title: inputMessage.substring(0, 50) + (inputMessage.length > 50 ? '...' : ''),
        description: description,
        priority: 'MEDIUM'
      });

      const botMessage = {
        id: `bot-new-${Date.now()}-${Math.random()}`,
        type: 'bot',
        content: response.advice.summary,
        detailed_advice: response.advice.detailed_advice,
        possible_outcomes: response.advice.possible_outcomes,
        recommended_actions: response.advice.recommended_actions,
        confidence_level: response.confidence_level,
        clarifying_questions: response.advice.clarifying_questions || [],
        follow_up_needed: response.advice.follow_up_needed,
        timestamp: new Date(),
        queryId: response.query.id
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      console.error('Submit query error:', error);
      const errorMessage = {
        id: `error-${Date.now()}-${Math.random()}`,
        type: 'bot',
        content: `Error: ${error.response?.data?.error || error.message || 'Failed to process request'}. Please try again with more details.`,
        timestamp: new Date(),
        isError: true
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  return (
    <div className="max-w-4xl mx-auto h-[calc(100vh-200px)] flex flex-col bg-white rounded-lg shadow">
      {/* Chat Header */}
      <div className="bg-blue-600 text-white p-4 rounded-t-lg">
        <div className="flex items-center space-x-2">
          <Bot className="h-6 w-6" />
          <h1 className="text-lg font-semibold">Legal Advice Assistant</h1>
        </div>
        <p className="text-blue-100 text-sm mt-1">Ask any legal question and get instant guidance</p>
      </div>

      {/* Messages Container */}
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((message) => (
          <div key={message.id} className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`max-w-3xl ${message.type === 'user' ? 'order-2' : 'order-1'}`}>
              <div className={`flex items-start space-x-2 ${message.type === 'user' ? 'flex-row-reverse space-x-reverse' : ''}`}>
                {/* Avatar */}
                <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${
                  message.type === 'user' ? 'bg-blue-600' : message.isError ? 'bg-red-500' : 'bg-gray-600'
                }`}>
                  {message.type === 'user' ? (
                    <User className="h-4 w-4 text-white" />
                  ) : (
                    <Bot className="h-4 w-4 text-white" />
                  )}
                </div>

                {/* Message Content */}
                <div className={`flex-1 ${message.type === 'user' ? 'text-right' : 'text-left'}`}>
                  <div className={`inline-block p-3 rounded-lg ${
                    message.type === 'user' 
                      ? 'bg-blue-600 text-white' 
                      : message.isError 
                        ? 'bg-red-50 text-red-800 border border-red-200'
                        : 'bg-gray-100 text-gray-800'
                  }`}>
                    {message.title && (
                      <div className="font-semibold text-sm mb-1">{message.title}</div>
                    )}
                    <div className="whitespace-pre-wrap">{message.content}</div>
                    
                    {/* Bot detailed response */}
                    {message.type === 'bot' && message.detailed_advice && (
                      <div className="mt-3 space-y-2">
                        <details className="cursor-pointer">
                          <summary className="font-semibold text-sm text-blue-600 hover:text-blue-800">
                            View Detailed Advice
                          </summary>
                          <div className="mt-2 p-3 bg-white rounded border text-sm">
                            <div className="whitespace-pre-wrap">{message.detailed_advice}</div>
                            
                            {message.possible_outcomes && (
                              <div className="mt-3">
                                <h4 className="font-semibold text-gray-700">Possible Outcomes:</h4>
                                <div className="whitespace-pre-wrap text-gray-600">{message.possible_outcomes}</div>
                              </div>
                            )}
                            
                            {message.recommended_actions && (
                              <div className="mt-3">
                                <h4 className="font-semibold text-gray-700">Recommended Actions:</h4>
                                <div className="whitespace-pre-wrap text-gray-600">{message.recommended_actions}</div>
                              </div>
                            )}
                            
                            {message.confidence_level && (
                              <div className="mt-3 text-xs text-gray-500">
                                Confidence Level: {message.confidence_level}
                              </div>
                            )}
                            
                            {/* Clarifying Questions */}
                            {message.clarifying_questions && message.clarifying_questions.length > 0 && (
                              <div className="mt-3 p-3 bg-blue-50 rounded border-l-4 border-blue-400">
                                <h4 className="font-semibold text-blue-800 text-sm mb-2">
                                  🤔 To provide better guidance, I'd like to know:
                                </h4>
                                <ul className="space-y-1">
                                  {message.clarifying_questions.map((question, idx) => (
                                    <li key={idx} className="text-sm text-blue-700">
                                      • {question}
                                    </li>
                                  ))}
                                </ul>
                                <p className="text-xs text-blue-600 mt-2">
                                  Feel free to provide more details in your next message!
                                </p>
                              </div>
                            )}
                          </div>
                        </details>
                      </div>
                    )}
                  </div>
                  
                  {/* Timestamp */}
                  <div className={`text-xs text-gray-500 mt-1 flex items-center ${
                    message.type === 'user' ? 'justify-end' : 'justify-start'
                  }`}>
                    <Clock className="h-3 w-3 mr-1" />
                    {message.timestamp.toLocaleTimeString()}
                  </div>
                </div>
              </div>
            </div>
          </div>
        ))}
        
        {/* Loading indicator */}
        {loading && (
          <div className="flex justify-start">
            <div className="flex items-start space-x-2">
              <div className="w-8 h-8 rounded-full bg-gray-600 flex items-center justify-center">
                <Bot className="h-4 w-4 text-white" />
              </div>
              <div className="bg-gray-100 p-3 rounded-lg">
                <div className="flex space-x-1">
                  <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                  <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay: '0.1s'}}></div>
                  <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{animationDelay: '0.2s'}}></div>
                </div>
              </div>
            </div>
          </div>
        )}
        
        <div ref={messagesEndRef} />
      </div>

      {/* Input Area */}
      <div className="border-t p-4">
        <div className="flex space-x-2">
          <textarea
            value={inputMessage}
            onChange={(e) => setInputMessage(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="Describe your legal situation in detail..."
            className="flex-1 p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-blue-500 resize-none"
            rows="2"
            disabled={loading}
          />
          <button
            onClick={handleSendMessage}
            disabled={!inputMessage.trim() || loading}
            className="px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed flex items-center"
          >
            <Send className="h-4 w-4" />
          </button>
        </div>
        <p className="text-xs text-gray-500 mt-2">
          Press Enter to send, Shift+Enter for new line. Characters: {inputMessage.length}
        </p>
      </div>
    </div>
  );
};

export default ChatBot;