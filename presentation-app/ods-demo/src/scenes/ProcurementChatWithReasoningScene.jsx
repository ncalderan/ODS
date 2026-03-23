import { useState, useRef, useEffect } from 'react'
import { motion } from 'framer-motion'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faPaperPlane, faSpinner, faFileContract, faArrowRight, faChevronDown, faChevronUp, faCog, faBrain } from '@fortawesome/free-solid-svg-icons'

const AGENT_ID = 'ods-procurement-assistant'

const FAQ_QUESTIONS = [
  { label: 'How do I register as a vendor?', question: 'How do I register as a state vendor?' },
  { label: 'Bid protest procedure', question: 'How do I protest a contract award?' },
  { label: 'Vendor responsibility docs', question: 'What documentation do I need for vendor responsibility?' },
  { label: 'Procurement thresholds', question: 'What are the procurement thresholds for competitive bidding?' },
  { label: 'Contracts by agency', question: 'Which agencies have the most active contracts?' },
  { label: 'MWBE requirements', question: 'What are MWBE requirements for state contracts?' },
  { label: 'Search active contracts', question: 'Show me active contracts for the Department of Health' },
  { label: 'Comptroller oversight', question: "What is the Comptroller's role in contract oversight?" },
]

async function queryProcurementAgent(question) {
  const useProxy = import.meta.env.DEV
  const baseUrl = useProxy ? '' : (import.meta.env.VITE_KIBANA_URL || '')
  const url = `${baseUrl}/api/agent_builder/converse`

  const headers = { 'Content-Type': 'application/json', 'kbn-xsrf': 'true' }
  if (!useProxy && import.meta.env.VITE_ELASTIC_API_KEY) {
    headers['Authorization'] = `ApiKey ${import.meta.env.VITE_ELASTIC_API_KEY}`
  }

  const res = await fetch(url, {
    method: 'POST',
    mode: useProxy ? 'same-origin' : 'cors',
    credentials: 'omit',
    headers,
    body: JSON.stringify({ input: question, agent_id: AGENT_ID })
  })

  if (!res.ok) throw new Error(`API error (${res.status}): ${await res.text()}`)

  const result = await res.json()
  let text = 'No response received'
  if (result?.response?.message) text = result.response.message
  else if (typeof result?.response === 'string') text = result.response
  else if (result?.message) text = result.message
  else if (result?.text) text = result.text
  else if (result?.content) text = result.content
  else console.warn('Unexpected API response:', result)

  return {
    response: String(text),
    steps: result?.steps || []
  }
}

function ReasoningStep({ step, isDark, isExpanded }) {
  if (step.type === 'reasoning') {
    return (
      <div className={`p-3 rounded-lg text-sm ${isDark ? 'bg-white/5' : 'bg-elastic-blue/5'}`}>
        <div className="flex items-center gap-2 mb-1.5">
          <FontAwesomeIcon icon={faBrain} className={`text-xs ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`} />
          <span className={`font-semibold text-xs ${isDark ? 'text-white/80' : 'text-elastic-dev-blue/80'}`}>Reasoning</span>
        </div>
        <p className={`text-xs ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>{step.reasoning}</p>
      </div>
    )
  }
  if (step.type === 'tool_call') {
    return (
      <div className={`p-3 rounded-lg text-sm ${isDark ? 'bg-white/5' : 'bg-elastic-blue/5'}`}>
        <div className="flex items-center gap-2 mb-1.5">
          <FontAwesomeIcon icon={faCog} className={`text-xs ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`} />
          <span className={`font-semibold text-xs ${isDark ? 'text-white/80' : 'text-elastic-dev-blue/80'}`}>Tool: {step.tool_id || `tool_call`}</span>
        </div>
        {step.params && (
          <pre className={`text-[10px] overflow-x-auto mt-1 p-2 rounded ${isDark ? 'bg-black/20 text-white/80' : 'bg-white/50 text-elastic-dev-blue/80'}`}>
            {JSON.stringify(step.params, null, 2)}
          </pre>
        )}
        {step.results && isExpanded && (
          <details className="mt-2">
            <summary className={`text-[10px] cursor-pointer ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>View results</summary>
            <pre className={`text-[10px] overflow-x-auto mt-1 p-2 rounded max-h-24 overflow-y-auto ${isDark ? 'bg-black/20 text-white/80' : 'bg-white/50 text-elastic-dev-blue/80'}`}>
              {JSON.stringify(step.results, null, 2)}
            </pre>
          </details>
        )}
      </div>
    )
  }
  return null
}

function ProcurementChatWithReasoningScene({ onNext }) {
  const { theme } = useTheme()
  const isDark = theme === 'dark'
  const [messages, setMessages] = useState([])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [expandedReasoning, setExpandedReasoning] = useState({})
  const messagesEndRef = useRef(null)
  const inputRef = useRef(null)

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  const sendQuestion = async (question) => {
    if (!question?.trim() || loading) return
    const q = question.trim()
    setInput('')
    setError(null)
    setMessages(prev => [...prev, { role: 'user', content: q }])
    setLoading(true)

    try {
      const start = Date.now()
      const result = await queryProcurementAgent(q)
      const elapsed = ((Date.now() - start) / 1000).toFixed(2)
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: result.response,
        responseTime: elapsed,
        steps: result.steps || []
      }])
      setExpandedReasoning(prev => ({ ...prev, [messages.length]: true }))
    } catch (e) {
      setError(e.message || 'Request failed')
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: `Sorry, I encountered an error: ${e.message}. Please check your API configuration.`,
        error: true,
        steps: []
      }])
    } finally {
      setLoading(false)
    }
  }

  const handleSubmit = (e) => {
    e.preventDefault()
    sendQuestion(input)
  }

  const toggleReasoning = (idx) => {
    setExpandedReasoning(prev => ({ ...prev, [idx]: !prev[idx] }))
  }

  return (
    <div className="scene flex flex-col h-full !py-0">
      {/* Header */}
      <motion.div
        className={`flex-shrink-0 px-6 py-4 border-b ${isDark ? 'border-white/10' : 'border-elastic-dev-blue/10'}`}
        initial={{ opacity: 0, y: -10 }}
        animate={{ opacity: 1, y: 0 }}
      >
        <div className="flex items-center justify-between max-w-5xl mx-auto">
          <div className="flex items-center gap-3">
            <div className={`w-12 h-12 rounded-xl flex items-center justify-center ${isDark ? 'bg-elastic-teal/20' : 'bg-elastic-blue/10'}`}>
              <FontAwesomeIcon icon={faFileContract} className={`text-xl ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`} />
            </div>
            <div>
              <h2 className={`text-xl font-bold ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                Procurement Assistant <span className="text-sm font-normal opacity-70">(with reasoning)</span>
              </h2>
              <p className={`text-sm ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                Ask about NY State procurement — see agent reasoning and tool executions
              </p>
            </div>
          </div>
        </div>
      </motion.div>

      {/* Main content: FAQ left, chat right */}
      <div className="flex-1 flex min-h-0">
        {/* Quick questions - left sidebar */}
        <motion.aside
          className={`flex-shrink-0 w-56 px-4 py-4 border-r ${isDark ? 'border-white/10 bg-white/5' : 'border-elastic-dev-blue/10 bg-elastic-blue/5'}`}
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.1 }}
        >
          <p className={`text-xs font-semibold mb-3 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
            Quick questions
          </p>
          <div className="flex flex-col gap-2">
            {FAQ_QUESTIONS.map((faq, i) => (
              <button
                key={i}
                onClick={() => sendQuestion(faq.question)}
                disabled={loading}
                className={`px-3 py-2 rounded-lg text-sm text-left transition-all ${
                  isDark
                    ? 'bg-white/10 text-white/90 hover:bg-white/20'
                    : 'bg-white text-elastic-dev-blue/90 hover:bg-elastic-blue/10'
                } disabled:opacity-50 disabled:cursor-not-allowed`}
              >
                {faq.label}
              </button>
            ))}
          </div>
        </motion.aside>

        {/* Chat area */}
        <div className={`flex-1 overflow-y-auto px-6 py-4 ${isDark ? 'bg-elastic-dev-blue/5' : 'bg-elastic-blue/5'}`}>
          <div className="max-w-3xl mx-auto space-y-4">
          {messages.length === 0 && (
            <div className={`text-center py-12 ${isDark ? 'text-white/50' : 'text-elastic-dev-blue/50'}`}>
              <p className="text-lg mb-2">Ask a question about NY State procurement</p>
              <p className="text-sm">Reasoning and tool executions will appear below each response</p>
            </div>
          )}

          {messages.map((msg, idx) => (
            <div key={idx} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div
                className={`max-w-[85%] rounded-2xl px-4 py-3 ${
                  msg.role === 'user'
                    ? isDark ? 'bg-elastic-teal text-elastic-dev-blue' : 'bg-elastic-blue text-white'
                    : isDark ? 'bg-white/10 text-white' : 'bg-white text-elastic-dev-blue'
                } ${msg.error ? 'border border-red-500/50' : ''}`}
              >
                <p className="text-sm whitespace-pre-wrap">{msg.content}</p>
                {msg.responseTime && (
                  <p className="text-xs mt-2 opacity-60">{msg.responseTime}s</p>
                )}
                {msg.role === 'assistant' && msg.steps?.length > 0 && (
                  <div className="mt-3 pt-3 border-t border-white/10">
                    <button
                      onClick={() => toggleReasoning(idx)}
                      className={`flex items-center gap-2 text-xs font-medium ${isDark ? 'text-elastic-teal hover:text-elastic-teal/80' : 'text-elastic-blue hover:text-elastic-blue/80'}`}
                    >
                      {expandedReasoning[idx] ? 'Hide reasoning' : 'Show reasoning & tools'}
                      <FontAwesomeIcon icon={expandedReasoning[idx] ? faChevronUp : faChevronDown} className="text-[10px]" />
                    </button>
                    {expandedReasoning[idx] && (
                      <div className="mt-4 space-y-3">
                        {msg.steps.map((step, si) => (
                          <ReasoningStep key={si} step={step} isDark={isDark} isExpanded={true} />
                        ))}
                      </div>
                    )}
                  </div>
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

          {error && (
            <p className="text-sm text-red-500">{error}</p>
          )}

          <div ref={messagesEndRef} />
        </div>
        </div>
      </div>

      {/* Chat input */}
      <div className={`flex-shrink-0 px-6 py-4 border-t ${isDark ? 'border-white/10 bg-elastic-dev-blue' : 'border-elastic-dev-blue/10 bg-white'}`}>
        <form onSubmit={handleSubmit} className="max-w-3xl mx-auto">
          <div className="flex gap-3">
            <input
              ref={inputRef}
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask about procurement, contracts, vendor registration..."
              className={`flex-1 px-4 py-3 rounded-xl border text-base ${
                isDark
                  ? 'bg-white/10 border-white/20 text-white placeholder-white/50'
                  : 'bg-white border-elastic-dev-blue/20 text-elastic-dev-blue'
              } focus:outline-none focus:ring-2 focus:ring-elastic-teal`}
              disabled={loading}
            />
            <button
              type="submit"
              disabled={!input.trim() || loading}
              className={`px-6 py-3 rounded-xl font-semibold transition-all ${
                isDark ? 'bg-elastic-teal text-elastic-dev-blue' : 'bg-elastic-blue text-white'
              } disabled:opacity-50 disabled:cursor-not-allowed`}
            >
              <FontAwesomeIcon icon={faPaperPlane} className="mr-2" />
              Send
            </button>
          </div>
        </form>
      </div>

      {/* Continue button */}
      <div className="flex-shrink-0 px-6 py-3 text-center">
        <button
          onClick={onNext}
          className={`text-sm font-medium ${isDark ? 'text-white/60 hover:text-white' : 'text-elastic-dev-blue/60 hover:text-elastic-dev-blue'}`}
        >
          Continue presentation <FontAwesomeIcon icon={faArrowRight} className="ml-1" />
        </button>
      </div>
    </div>
  )
}

export default ProcurementChatWithReasoningScene
