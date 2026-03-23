import { motion } from 'framer-motion'
import { useState } from 'react'
import { useTheme } from '../context/ThemeContext'
import ChatbotWidget from '../components/ChatbotWidget'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { 
  faTicket, 
  faChartLine, 
  faRobot, 
  faDatabase, 
  faArrowRight,
  faExternalLinkAlt,
  faUsers,
  faClock,
  faCheckCircle
} from '@fortawesome/free-solid-svg-icons'

const demoFeatures = [
  {
    id: 'ticketing',
    title: 'IT Service Ticketing',
    description: '50,000+ tickets analyzed',
    icon: faTicket,
    color: '#0B64DD',
    metrics: [
      { label: 'Total Tickets', value: '50,000+' },
      { label: 'Categories', value: '5' },
      { label: 'Avg Resolution', value: '2.5 hrs' }
    ],
    link: 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/kibana#/discover'
  },
  {
    id: 'analytics',
    title: 'Real-time Analytics',
    description: 'Dashboards & visualizations',
    icon: faChartLine,
    color: '#48EFCF',
    metrics: [
      { label: 'Dashboards', value: '3+' },
      { label: 'Visualizations', value: '12+' },
      { label: 'Data Views', value: '2' }
    ],
    link: 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/kibana#/dashboards'
  },
  {
    id: 'agent',
    title: 'AI Assistant',
    description: 'Natural language queries',
    icon: faRobot,
    color: '#F04E98',
    metrics: [
      { label: 'Agents', value: '2' },
      { label: 'Tools', value: '15+' },
      { label: 'Response Time', value: '<5s' }
    ],
    link: 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/ml/ai_assistants'
  },
  {
    id: 'knowledge',
    title: 'Knowledge Base',
    description: 'Self-service chatbot',
    icon: faDatabase,
    color: '#FEC514',
    metrics: [
      { label: 'KB Entries', value: '35+' },
      { label: 'Categories', value: '7' },
      { label: 'Deflection Rate', value: '60%+' }
    ],
    link: 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/ml/knowledge_base'
  }
]

const useCases = [
  {
    title: 'Ticket Analytics',
    description: 'Query ticket data with natural language',
    example: '"What tickets were submitted in the last week?"',
    icon: faTicket
  },
  {
    title: 'Self-Service Chatbot',
    description: 'Help users before they submit tickets',
    example: '"How do I reset my password?"',
    icon: faRobot
  },
  {
    title: 'Resolution Insights',
    description: 'Analyze resolution times and patterns',
    example: '"What\'s the average resolution time for VPN issues?"',
    icon: faClock
  },
  {
    title: 'Deflection Analysis',
    description: 'Identify chatbot automation opportunities',
    example: '"Which tickets could be handled by chatbot?"',
    icon: faCheckCircle
  }
]

function ODSDemoScene({ onNext }) {
  const { theme } = useTheme()
  const isDark = theme === 'dark'
  const [activeFeature, setActiveFeature] = useState(0)
  const [showAnalyticsChatbot, setShowAnalyticsChatbot] = useState(false)
  const [showSelfServiceChatbot, setShowSelfServiceChatbot] = useState(false)

  return (
    <div className="scene !py-4">
      <div className="max-w-7xl mx-auto w-full">
        {/* Header */}
        <motion.div
          className="text-center mb-8"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <span className={`text-eyebrow text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            Live Demo
          </span>
          <h2 className={`text-headline text-5xl md:text-6xl font-extrabold mt-2 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Operational Data Store <span className="gradient-text">Demo</span>
          </h2>
          <p className={`text-body text-lg mt-4 max-w-3xl mx-auto ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            New York State ODS powered by Elasticsearch with Agentic AI capabilities
          </p>
        </motion.div>

        {/* Demo Features Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-4 mb-8">
          {demoFeatures.map((feature, index) => (
            <motion.div
              key={feature.id}
              className={`relative rounded-2xl p-6 cursor-pointer transition-all ${
                activeFeature === index
                  ? isDark ? 'bg-white/10 border-2 border-white/20' : 'bg-white border-2 border-elastic-blue/30'
                  : isDark ? 'bg-white/5 border border-white/10 hover:bg-white/8' : 'bg-white/60 border border-elastic-dev-blue/10 hover:bg-white/80'
              }`}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.1 + index * 0.05 }}
              onClick={() => setActiveFeature(index)}
              whileHover={{ scale: 1.02, y: -2 }}
              whileTap={{ scale: 0.98 }}
            >
              {/* Icon */}
              <div className="mb-4">
                <div 
                  className="w-12 h-12 rounded-xl flex items-center justify-center"
                  style={{ backgroundColor: `${feature.color}20` }}
                >
                  <FontAwesomeIcon 
                    icon={feature.icon} 
                    className="text-2xl"
                    style={{ color: feature.color }}
                  />
                </div>
              </div>

              {/* Title & Description */}
              <h3 className={`text-xl font-bold mb-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                {feature.title}
              </h3>
              <p className={`text-sm mb-4 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                {feature.description}
              </p>

              {/* Metrics */}
              <div className="space-y-2 mb-4">
                {feature.metrics.map((metric, idx) => (
                  <div key={idx} className="flex justify-between items-center">
                    <span className={`text-xs ${isDark ? 'text-white/50' : 'text-elastic-dev-blue/50'}`}>
                      {metric.label}
                    </span>
                    <span className={`text-sm font-semibold ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                      {metric.value}
                    </span>
                  </div>
                ))}
              </div>

              {/* Link */}
              <a
                href={feature.link}
                target="_blank"
                rel="noopener noreferrer"
                className={`inline-flex items-center gap-2 text-sm font-medium transition-colors ${
                  isDark ? 'text-elastic-teal hover:text-elastic-teal/80' : 'text-elastic-blue hover:text-elastic-blue/80'
                }`}
                onClick={(e) => e.stopPropagation()}
              >
                View in Kibana
                <FontAwesomeIcon icon={faExternalLinkAlt} className="text-xs" />
              </a>
            </motion.div>
          ))}
        </div>

        {/* Use Cases Section */}
        <motion.div
          className="mb-8"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.5 }}
        >
          <h3 className={`text-2xl font-bold mb-4 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
            Demo Scenarios
          </h3>
          <div className="grid md:grid-cols-2 gap-4">
            {useCases.map((useCase, index) => (
              <motion.div
                key={useCase.title}
                className={`rounded-xl p-6 border ${
                  isDark ? 'bg-white/5 border-white/10' : 'bg-white/60 border-elastic-dev-blue/10'
                }`}
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: 0.6 + index * 0.1 }}
                whileHover={{ scale: 1.02 }}
              >
                <div className="flex items-start gap-4">
                  <div className={`w-10 h-10 rounded-lg flex items-center justify-center flex-shrink-0 ${
                    isDark ? 'bg-white/10' : 'bg-elastic-blue/10'
                  }`}>
                    <FontAwesomeIcon 
                      icon={useCase.icon} 
                      className={`text-lg ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}
                    />
                  </div>
                  <div className="flex-1">
                    <h4 className={`text-lg font-semibold mb-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                      {useCase.title}
                    </h4>
                    <p className={`text-sm mb-3 ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                      {useCase.description}
                    </p>
                    <div className={`text-xs font-mono p-2 rounded ${
                      isDark ? 'bg-white/5 text-elastic-teal' : 'bg-elastic-blue/5 text-elastic-blue'
                    }`}>
                      {useCase.example}
                    </div>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        </motion.div>

        {/* Key Metrics Banner */}
        <motion.div
          className={`rounded-2xl p-6 border ${
            isDark ? 'bg-gradient-to-r from-elastic-blue/20 to-elastic-teal/20 border-white/10' : 'bg-gradient-to-r from-elastic-blue/10 to-elastic-teal/10 border-elastic-blue/20'
          }`}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.9 }}
        >
          <div className="grid md:grid-cols-4 gap-6 text-center">
            <div>
              <div className={`text-3xl font-bold mb-1 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                50K+
              </div>
              <div className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                Tickets Analyzed
              </div>
            </div>
            <div>
              <div className={`text-3xl font-bold mb-1 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                60%+
              </div>
              <div className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                Chatbot Deflection
              </div>
            </div>
            <div>
              <div className={`text-3xl font-bold mb-1 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                &lt;5s
              </div>
              <div className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                Response Time
              </div>
            </div>
            <div>
              <div className={`text-3xl font-bold mb-1 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                2
              </div>
              <div className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                AI Agents
              </div>
            </div>
          </div>
        </motion.div>

        {/* Chatbot Toggle Buttons */}
        <motion.div
          className="flex gap-4 justify-center mt-8 mb-6"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1 }}
        >
          <button
            onClick={() => {
              setShowAnalyticsChatbot(!showAnalyticsChatbot)
              setShowSelfServiceChatbot(false)
            }}
            className={`px-6 py-3 rounded-xl font-semibold transition-all flex items-center gap-2 ${
              showAnalyticsChatbot
                ? isDark
                  ? 'bg-elastic-teal text-elastic-dev-blue'
                  : 'bg-elastic-blue text-white'
                : isDark
                  ? 'bg-white/10 text-white hover:bg-white/20'
                  : 'bg-white text-elastic-dev-blue hover:bg-elastic-blue/10'
            }`}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            <FontAwesomeIcon icon={faChartLine} />
            Analytics Chatbot
          </button>
          <button
            onClick={() => {
              setShowSelfServiceChatbot(!showSelfServiceChatbot)
              setShowAnalyticsChatbot(false)
            }}
            className={`px-6 py-3 rounded-xl font-semibold transition-all flex items-center gap-2 ${
              showSelfServiceChatbot
                ? isDark
                  ? 'bg-elastic-teal text-elastic-dev-blue'
                  : 'bg-elastic-blue text-white'
                : isDark
                  ? 'bg-white/10 text-white hover:bg-white/20'
                  : 'bg-white text-elastic-dev-blue hover:bg-elastic-blue/10'
            }`}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            <FontAwesomeIcon icon={faRobot} />
            Self-Service Chatbot
          </button>
        </motion.div>

        {/* CTA */}
        <motion.div
          className="text-center"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 1.1 }}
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

      {/* Embedded Chatbots */}
      {showAnalyticsChatbot && (
        <ChatbotWidget
          agentId="ods-analytics-assistant"
          agentName="Analytics Assistant"
          position="bottom-right"
        />
      )}
      {showSelfServiceChatbot && (
        <ChatbotWidget
          agentId="ods-ticket-submission-assistant"
          agentName="Self-Service Assistant"
          position="bottom-right"
        />
      )}
    </div>
  )
}

export default ODSDemoScene
