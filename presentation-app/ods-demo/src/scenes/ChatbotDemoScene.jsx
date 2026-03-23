import { motion } from 'framer-motion'
import { useState } from 'react'
import { useTheme } from '../context/ThemeContext'
import ChatbotWidget from '../components/ChatbotWidget'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faRobot, faChartLine, faArrowRight } from '@fortawesome/free-solid-svg-icons'

function ChatbotDemoScene({ onNext }) {
  const { theme } = useTheme()
  const isDark = theme === 'dark'
  const [activeChatbot, setActiveChatbot] = useState(null)

  const chatbots = [
    {
      id: 'analytics',
      name: 'Analytics Assistant',
      agentId: 'ods-analytics-assistant',
      description: 'Ask questions about ticket data and analytics',
      icon: faChartLine,
      color: '#0B64DD',
      examples: [
        'What tickets were submitted last week?',
        'What are the most common IT issues?',
        'Show me resolution times by category'
      ]
    },
    {
      id: 'self-service',
      name: 'Self-Service Assistant',
      agentId: 'ods-ticket-submission-assistant',
      description: 'Get instant answers to common IT questions',
      icon: faRobot,
      color: '#48EFCF',
      examples: [
        'How do I reset my password?',
        'How do I connect to VPN?',
        'My email isn\'t working'
      ]
    }
  ]

  return (
    <div className="scene !py-6 relative">
      <div className="max-w-7xl mx-auto w-full">
        {/* Header */}
        <motion.div
          className="text-center mb-8"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <span className={`text-eyebrow text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            Interactive Demo
          </span>
          <h2 className={`text-headline text-5xl md:text-6xl font-extrabold mt-2 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Chatbot <span className="gradient-text">Demonstration</span>
          </h2>
          <p className={`text-body text-lg mt-4 max-w-3xl mx-auto ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            Try our AI assistants - ask questions and get instant answers
          </p>
        </motion.div>

        {/* Chatbot Cards */}
        <div className="grid md:grid-cols-2 gap-6 mb-8">
          {chatbots.map((chatbot, index) => (
            <motion.div
              key={chatbot.id}
              className={`rounded-2xl p-6 border cursor-pointer transition-all ${
                activeChatbot === chatbot.id
                  ? isDark ? 'bg-white/10 border-white/30' : 'bg-white border-elastic-blue/30'
                  : isDark ? 'bg-white/5 border-white/10 hover:bg-white/8' : 'bg-white/60 border-elastic-dev-blue/10 hover:bg-white/80'
              }`}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.1 + index * 0.1 }}
              onClick={() => setActiveChatbot(activeChatbot === chatbot.id ? null : chatbot.id)}
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
            >
              <div className="flex items-start gap-4">
                <div 
                  className="w-14 h-14 rounded-xl flex items-center justify-center flex-shrink-0"
                  style={{ backgroundColor: `${chatbot.color}20` }}
                >
                  <FontAwesomeIcon 
                    icon={chatbot.icon} 
                    className="text-2xl"
                    style={{ color: chatbot.color }}
                  />
                </div>
                <div className="flex-1">
                  <h3 className={`text-2xl font-bold mb-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                    {chatbot.name}
                  </h3>
                  <p className={`text-sm mb-4 ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                    {chatbot.description}
                  </p>
                  <div className="space-y-2">
                    <p className={`text-xs font-semibold ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                      Try asking:
                    </p>
                    {chatbot.examples.map((example, idx) => (
                      <div
                        key={idx}
                        className={`text-xs p-2 rounded ${
                          isDark ? 'bg-white/5 text-white/80' : 'bg-elastic-blue/5 text-elastic-blue'
                        }`}
                      >
                        "{example}"
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </motion.div>
          ))}
        </div>

        {/* Instructions */}
        <motion.div
          className={`rounded-xl p-6 mb-8 ${
            isDark ? 'bg-white/5 border border-white/10' : 'bg-white/60 border border-elastic-dev-blue/10'
          }`}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
        >
          <h3 className={`text-lg font-semibold mb-3 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
            💡 How to Use
          </h3>
          <ol className={`space-y-2 text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            <li>1. Click on a chatbot card above to activate it</li>
            <li>2. A chat widget will appear in the bottom-right corner</li>
            <li>3. Type your question and press Enter</li>
            <li>4. Get instant answers powered by AI</li>
            <li>5. Response time is displayed with each answer</li>
          </ol>
        </motion.div>

        {/* CTA */}
        <motion.div
          className="text-center"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.6 }}
        >
          <button
            onClick={onNext}
            className={`px-8 py-4 rounded-xl font-semibold text-lg transition-all ${
              isDark 
                ? 'bg-elastic-teal text-elastic-dev-blue hover:bg-elastic-teal/90' 
                : 'bg-elastic-blue text-white hover:bg-elastic-blue/90'
            }`}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            Continue Presentation
            <FontAwesomeIcon icon={faArrowRight} className="ml-2" />
          </button>
        </motion.div>
      </div>

      {/* Chatbot Widgets */}
      {activeChatbot && (
        <ChatbotWidget
          agentId={chatbots.find(c => c.id === activeChatbot)?.agentId}
          agentName={chatbots.find(c => c.id === activeChatbot)?.name}
          position="bottom-right"
        />
      )}
    </div>
  )
}

export default ChatbotDemoScene
