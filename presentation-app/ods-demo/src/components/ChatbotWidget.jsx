import { useState, useRef, useEffect } from 'react'
import { motion, AnimatePresence } from 'framer-motion'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faRobot, faTimes, faPaperPlane, faSpinner } from '@fortawesome/free-solid-svg-icons'

const KIBANA_URL = import.meta.env.VITE_KIBANA_URL || 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com'
const API_KEY = import.meta.env.VITE_ELASTIC_API_KEY || ''

async function queryAgent(question, agentId) {
  // Use proxy in development (via Vite), direct URL in production
  const useProxy = import.meta.env.DEV
  const baseUrl = useProxy ? '' : KIBANA_URL
  const url = `${baseUrl}/api/agent_builder/converse`
  
  const headers = {
    'Content-Type': 'application/json',
    'kbn-xsrf': 'true'
  }
  
  // In development, proxy adds auth header automatically
  // In production, we need to add it manually (if CORS allows)
  if (!useProxy && API_KEY) {
    headers['Authorization'] = `ApiKey ${API_KEY}`
  }
  
  try {
    const response = await fetch(url, {
      method: 'POST',
      mode: useProxy ? 'same-origin' : 'cors',
      credentials: 'omit',
      headers: headers,
      body: JSON.stringify({
        input: question,
        agent_id: agentId
      })
    })
    
    if (!response.ok) {
      const errorText = await response.text()
      throw new Error(`API error (${response.status}): ${errorText}`)
    }
    
    const result = await response.json()
    
    // Extract response text from Agent Builder API response structure
    // API returns: { response: { message: "..." }, steps: [...], ... }
    let responseText = 'No response received'
    
    if (result && typeof result === 'object') {
      // Agent Builder API structure: result.response.message
      if (result.response && result.response.message) {
        responseText = result.response.message
      }
      // Fallback to other possible structures
      else if (result.response && typeof result.response === 'string') {
        responseText = result.response
      }
      else if (result.message) {
        responseText = result.message
      }
      else if (result.text) {
        responseText = result.text
      }
      else if (result.content) {
        responseText = result.content
      }
      else {
        // Last resort: stringify the response object for debugging
        console.warn('Unexpected API response structure:', result)
        responseText = JSON.stringify(result, null, 2)
      }
    } else if (typeof result === 'string') {
      responseText = result
    }
    
    return { response: responseText }
  } catch (error) {
    // Enhanced error handling
    if (error.message.includes('Failed to fetch') || error.name === 'TypeError') {
      const proxyHint = useProxy 
        ? 'Proxy should handle this. Check vite.config.js and restart dev server.'
        : 'CORS error. Enable CORS in Kibana or use a proxy server.'
      throw new Error(`Connection error: ${error.message}. ${proxyHint}`)
    }
    throw error
  }
}

function ChatbotWidget({ agentId, agentName, position = 'bottom-right' }) {
  const { theme } = useTheme()
  const isDark = theme === 'dark'
  const [isOpen, setIsOpen] = useState(false)
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const messagesEndRef = useRef(null)
  const inputRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const handleSend = async (e) => {
    e.preventDefault()
    if (!input.trim() || isLoading) return

    const userMessage = input.trim()
    setInput('')
    setMessages(prev => [...prev, { role: 'user', content: userMessage }])
    setIsLoading(true)

    try {
      const startTime = Date.now()
      const result = await queryAgent(userMessage, agentId)
      const responseTime = ((Date.now() - startTime) / 1000).toFixed(2)
      
      // Extract response text - queryAgent now returns { response: string }
      const responseText = result?.response || 'No response received'
      
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: String(responseText), // Ensure it's always a string
        responseTime: responseTime
      }])
    } catch (error) {
      // Extract error message safely
      let errorMessage = 'Unknown error occurred'
      if (error && typeof error === 'object') {
        errorMessage = error.message || error.toString() || JSON.stringify(error)
      } else if (error) {
        errorMessage = String(error)
      }
      
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: `Sorry, I encountered an error: ${errorMessage}. Please check your API configuration.`,
        error: true
      }])
    } finally {
      setIsLoading(false)
    }
  }

  const positionClasses = {
    'bottom-right': 'bottom-4 right-4',
    'bottom-left': 'bottom-4 left-4',
    'top-right': 'top-4 right-4',
    'top-left': 'top-4 left-4'
  }

  return (
    <div className={`fixed ${positionClasses[position]} z-50`}>
      {/* Chat Window */}
      <AnimatePresence>
        {isOpen && (
          <motion.div
            initial={{ opacity: 0, y: 20, scale: 0.95 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 20, scale: 0.95 }}
            className={`w-96 h-[600px] rounded-2xl shadow-2xl flex flex-col ${
              isDark ? 'bg-elastic-dev-blue border border-white/20' : 'bg-white border border-elastic-dev-blue/20'
            }`}
          >
            {/* Header */}
            <div className={`flex items-center justify-between p-4 border-b ${
              isDark ? 'border-white/10' : 'border-elastic-dev-blue/10'
            }`}>
              <div className="flex items-center gap-3">
                <div className={`w-10 h-10 rounded-full flex items-center justify-center ${
                  isDark ? 'bg-elastic-teal/20' : 'bg-elastic-blue/10'
                }`}>
                  <FontAwesomeIcon 
                    icon={faRobot} 
                    className={`text-xl ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}
                  />
                </div>
                <div>
                  <h3 className={`font-semibold ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                    {agentName}
                  </h3>
                  <p className={`text-xs ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                    Ask me anything
                  </p>
                </div>
              </div>
              <button
                onClick={() => setIsOpen(false)}
                className={`w-8 h-8 rounded-full flex items-center justify-center transition-colors ${
                  isDark ? 'hover:bg-white/10 text-white/70' : 'hover:bg-elastic-dev-blue/10 text-elastic-dev-blue/70'
                }`}
              >
                <FontAwesomeIcon icon={faTimes} />
              </button>
            </div>

            {/* Messages */}
            <div className="flex-1 overflow-y-auto p-4 space-y-4">
              {messages.length === 0 && (
                <div className={`text-center py-8 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                  <FontAwesomeIcon icon={faRobot} className="text-4xl mb-4 opacity-50" />
                  <p>Start a conversation!</p>
                  <p className="text-sm mt-2">Try asking: "How do I reset my password?"</p>
                </div>
              )}
              
              {messages.map((msg, idx) => (
                <div
                  key={idx}
                  className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}
                >
                  <div
                    className={`max-w-[80%] rounded-2xl px-4 py-2 ${
                      msg.role === 'user'
                        ? isDark
                          ? 'bg-elastic-teal text-elastic-dev-blue'
                          : 'bg-elastic-blue text-white'
                        : isDark
                          ? 'bg-white/10 text-white'
                          : 'bg-elastic-dev-blue/10 text-elastic-dev-blue'
                    } ${msg.error ? 'border border-red-500/50' : ''}`}
                  >
                    <p className="text-sm whitespace-pre-wrap">
                      {typeof msg.content === 'string' ? msg.content : String(msg.content)}
                    </p>
                    {msg.responseTime && (
                      <p className={`text-xs mt-1 opacity-60`}>
                        {msg.responseTime}s
                      </p>
                    )}
                  </div>
                </div>
              ))}
              
              {isLoading && (
                <div className="flex justify-start">
                  <div className={`rounded-2xl px-4 py-2 ${
                    isDark ? 'bg-white/10' : 'bg-elastic-dev-blue/10'
                  }`}>
                    <FontAwesomeIcon icon={faSpinner} className="animate-spin" />
                  </div>
                </div>
              )}
              
              <div ref={messagesEndRef} />
            </div>

            {/* Input */}
            <form onSubmit={handleSend} className={`p-4 border-t ${
              isDark ? 'border-white/10' : 'border-elastic-dev-blue/10'
            }`}>
              <div className="flex gap-2">
                <input
                  ref={inputRef}
                  type="text"
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  placeholder="Type your question..."
                  className={`flex-1 px-4 py-2 rounded-xl border ${
                    isDark
                      ? 'bg-white/5 border-white/20 text-white placeholder-white/50'
                      : 'bg-white border-elastic-dev-blue/20 text-elastic-dev-blue placeholder-elastic-dev-blue/50'
                  } focus:outline-none focus:ring-2 ${
                    isDark ? 'focus:ring-elastic-teal' : 'focus:ring-elastic-blue'
                  }`}
                  disabled={isLoading}
                />
                <button
                  type="submit"
                  disabled={!input.trim() || isLoading}
                  className={`px-4 py-2 rounded-xl transition-all ${
                    isDark
                      ? 'bg-elastic-teal text-elastic-dev-blue hover:bg-elastic-teal/90'
                      : 'bg-elastic-blue text-white hover:bg-elastic-blue/90'
                  } disabled:opacity-50 disabled:cursor-not-allowed`}
                >
                  <FontAwesomeIcon icon={faPaperPlane} />
                </button>
              </div>
            </form>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Toggle Button */}
      {!isOpen && (
        <motion.button
          initial={{ scale: 0 }}
          animate={{ scale: 1 }}
          onClick={() => setIsOpen(true)}
          className={`w-16 h-16 rounded-full shadow-lg flex items-center justify-center transition-all ${
            isDark
              ? 'bg-elastic-teal text-elastic-dev-blue hover:bg-elastic-teal/90'
              : 'bg-elastic-blue text-white hover:bg-elastic-blue/90'
          }`}
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.95 }}
        >
          <FontAwesomeIcon icon={faRobot} className="text-2xl" />
        </motion.button>
      )}
    </div>
  )
}

export default ChatbotWidget
