import { useState, useRef, useEffect } from 'react'
import { motion } from 'framer-motion'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faRobot, faChartLine, faPaperPlane, faSpinner } from '@fortawesome/free-solid-svg-icons'
import AgentResponseRenderer from '../components/AgentResponseRenderer'

const useProxy = import.meta.env.DEV
const baseUrl = useProxy ? '' : (import.meta.env.VITE_KIBANA_URL || '')
const API_KEY = import.meta.env.VITE_ELASTIC_API_KEY || ''

const CHATBOTS = [
  {
    id: 'analytics',
    name: 'Analytics Assistant',
    agentId: 'ods-analytics-assistant',
    icon: faChartLine,
    color: '#0B64DD',
    examples: [
      'What tickets were submitted last week?',
      'What are the most common IT issues?',
      'Show me resolution times by category',
      'Tickets by department'
    ]
  },
  {
    id: 'self-service',
    name: 'Self-Service Assistant',
    agentId: 'ods-ticket-submission-assistant',
    icon: faRobot,
    color: '#48EFCF',
    examples: [
      'How do I reset my password?',
      'How do I connect to VPN?',
      'My email isn\'t working',
      'Printer not working'
    ]
  }
]

async function queryAgent(question, agentId) {
  const url = `${baseUrl}/api/agent_builder/converse`
  const headers = { 'Content-Type': 'application/json', 'kbn-xsrf': 'true' }
  if (!useProxy && API_KEY) headers['Authorization'] = `ApiKey ${API_KEY}`

  const res = await fetch(url, {
    method: 'POST',
    mode: useProxy ? 'same-origin' : 'cors',
    credentials: 'omit',
    headers,
    body: JSON.stringify({ input: question, agent_id: agentId })
  })
  if (!res.ok) throw new Error(`API error (${res.status}): ${await res.text()}`)

  const result = await res.json()
  let text = 'No response received'
  if (result?.response?.message) text = result.response.message
  else if (typeof result?.response === 'string') text = result.response
  else if (result?.message) text = result.message
  else if (result?.text) text = result.text
  return { response: String(text) }
}

function DualChatbotScene({ onNext }) {
  const { theme } = useTheme()
  const isDark = theme === 'dark'
  const [activeChatbot, setActiveChatbot] = useState('analytics')
  const [messagesByChatbot, setMessagesByChatbot] = useState({ analytics: [], 'self-service': [] })
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const messagesEndRef = useRef(null)

  const current = CHATBOTS.find(c => c.id === activeChatbot)
  const messages = messagesByChatbot[activeChatbot] ?? []

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const sendQuestion = async (question) => {
    if (!question?.trim() || loading || !current) return
    const q = question.trim()
    const chatbotId = activeChatbot
    setInput('')
    const addMessage = (msg) => setMessagesByChatbot(prev => ({
      ...prev,
      [chatbotId]: [...(prev[chatbotId] ?? []), msg]
    }))

    addMessage({ role: 'user', content: q })
    setLoading(true)

    try {
      const start = Date.now()
      const result = await queryAgent(q, current.agentId)
      const elapsed = ((Date.now() - start) / 1000).toFixed(2)
      addMessage({
        role: 'assistant',
        content: result.response,
        responseTime: elapsed,
        isAnalytics: chatbotId === 'analytics'
      })
    } catch (e) {
      addMessage({
        role: 'assistant',
        content: `Sorry, I encountered an error: ${e.message}. Please check your API configuration.`,
        error: true,
        isAnalytics: false
      })
    } finally {
      setLoading(false)
    }
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    sendQuestion(input)
  }

  return (
    <div className="scene flex flex-col h-full !py-0">
      {/* Header with toggle */}
      <motion.div
        className={`flex-shrink-0 px-6 py-5 border-b ${isDark ? 'border-white/10' : 'border-elastic-dev-blue/10'}`}
        initial={{ opacity: 0, y: -10 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <div className="flex flex-col gap-4 max-w-5xl mx-auto">
          <h2 className={`text-xl font-bold ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
            AI Assistants
          </h2>
          <div className="flex gap-2">
            {CHATBOTS.map((c) => (
              <button
                key={c.id}
                onClick={() => setActiveChatbot(c.id)}
                className={`px-4 py-2 rounded-xl font-medium transition-all flex items-center gap-2 ${
                  activeChatbot === c.id
                    ? isDark ? 'bg-elastic-teal text-elastic-dev-blue' : 'bg-elastic-blue text-white'
                    : isDark ? 'bg-white/10 text-white/70 hover:bg-white/20' : 'bg-elastic-blue/10 text-elastic-dev-blue/70 hover:bg-elastic-blue/20'
                }`}
              >
                <FontAwesomeIcon icon={c.icon} />
                {c.name}
              </button>
            ))}
          </div>
        </div>
      </motion.div>

      {/* Main content: FAQ left, chat right */}
      <div className="flex-1 flex min-h-0">
        {/* Quick questions - left sidebar, stacked vertically */}
        <motion.aside
          className={`flex-shrink-0 w-56 px-4 py-4 border-r ${isDark ? 'border-white/10 bg-white/5' : 'border-elastic-dev-blue/10 bg-elastic-blue/5'}`}
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.05 }}
        >
          <p className={`text-xs font-semibold mb-3 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
            Try asking
          </p>
          <div className="flex flex-col gap-2">
            {current?.examples.map((ex, i) => (
              <button
                key={i}
                onClick={() => sendQuestion(ex)}
                disabled={loading}
                className={`px-3 py-2 rounded-lg text-sm text-left transition-all ${
                  isDark ? 'bg-white/10 text-white/90 hover:bg-white/20' : 'bg-white text-elastic-dev-blue/90 hover:bg-elastic-blue/10'
                } disabled:opacity-50`}
              >
                {ex}
              </button>
            ))}
          </div>
        </motion.aside>

        {/* Chat area */}
        <div className={`flex-1 overflow-y-auto px-6 py-4 ${isDark ? 'bg-elastic-dev-blue/5' : 'bg-elastic-blue/5'}`}>
          <div className="max-w-3xl mx-auto space-y-4">
          {messages.length === 0 && (
            <div className={`text-center py-12 ${isDark ? 'text-white/50' : 'text-elastic-dev-blue/50'}`}>
              <FontAwesomeIcon icon={current?.icon} className="text-4xl mb-4 opacity-50" />
              <p className="text-lg mb-2">Ask {current?.name}</p>
              <p className="text-sm">Use the toggle above to switch between Analytics and Self-Service</p>
            </div>
          )}

          {messages.map((msg, idx) => (
            <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div
                className={`max-w-[90%] rounded-2xl px-4 py-3 ${
                  msg.role === 'user'
                    ? isDark ? 'bg-elastic-teal text-elastic-dev-blue' : 'bg-elastic-blue text-white'
                    : isDark ? 'bg-white/10 text-white' : 'bg-white text-elastic-dev-blue'
                } ${msg.error ? 'border border-red-500/50' : ''}`}
              >
                {msg.role === 'assistant' && msg.isAnalytics ? (
                  <AgentResponseRenderer
                    content={msg.content}
                    isDark={isDark}
                    isAnalytics={true}
                  />
                ) : (
                  <p className="text-sm whitespace-pre-wrap">{msg.content}</p>
                )}
                {msg.responseTime && (
                  <p className="text-xs mt-2 opacity-60">{msg.responseTime}s</p>
                )}
              </div>
            </div>
          ))}

          {loading && (
            <div className="flex justify-start">
              <div className={`rounded-2xl px-4 py-3 ${isDark ? 'bg-white/10' : 'bg-white'}`}>
                <FontAwesomeIcon icon={faSpinner} className="animate-spin" />
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>
        </div>
      </div>

      {/* Input */}
      <div className={`flex-shrink-0 px-6 py-4 border-t ${isDark ? 'border-white/10 bg-elastic-dev-blue' : 'border-elastic-dev-blue/10 bg-white'}`}>
        <form onSubmit={handleSubmit} className="max-w-3xl mx-auto">
          <div className="flex gap-3">
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder={`Ask ${current?.name}...`}
              className={`flex-1 px-4 py-3 rounded-xl border text-base ${
                isDark ? 'bg-white/10 border-white/20 text-white placeholder-white/50' : 'bg-white border-elastic-dev-blue/20 text-elastic-dev-blue'
              } focus:outline-none focus:ring-2 focus:ring-elastic-teal`}
              disabled={loading}
            />
            <button
              type="submit"
              disabled={!input.trim() || loading}
              className={`px-6 py-3 rounded-xl font-semibold ${
                isDark ? 'bg-elastic-teal text-elastic-dev-blue' : 'bg-elastic-blue text-white'
              } disabled:opacity-50`}
            >
              <FontAwesomeIcon icon={faPaperPlane} className="mr-2" />
              Send
            </button>
          </div>
        </form>
      </div>

      <div className="flex-shrink-0 px-6 py-2 text-center">
        <button
          onClick={onNext}
          className={`text-sm ${isDark ? 'text-white/60 hover:text-white' : 'text-elastic-dev-blue/60 hover:text-elastic-dev-blue'}`}
        >
          Continue presentation
        </button>
      </div>
    </div>
  )
}

export default DualChatbotScene
