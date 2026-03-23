import { motion } from 'framer-motion'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { 
  faDatabase, 
  faChartLine, 
  faRobot,
  faSearch,
  faBolt,
  faShieldHalved
} from '@fortawesome/free-solid-svg-icons'

const solutions = [
  {
    title: 'Unified Data Store',
    description: 'All operational data in one place',
    icon: faDatabase,
    color: '#0B64DD',
    benefits: ['Single source of truth', 'No data duplication', 'Simplified access']
  },
  {
    title: 'Real-time Analytics',
    description: 'Instant insights and dashboards',
    icon: faChartLine,
    color: '#48EFCF',
    benefits: ['Live dashboards', 'Custom visualizations', 'Trend analysis']
  },
  {
    title: 'AI-Powered Queries',
    description: 'Natural language data exploration',
    icon: faRobot,
    color: '#F04E98',
    benefits: ['Ask questions naturally', 'Get instant answers', 'No SQL required']
  },
  {
    title: 'Self-Service Chatbot',
    description: 'Help users before they submit tickets',
    icon: faSearch,
    color: '#FEC514',
    benefits: ['60%+ deflection rate', 'Instant responses', '24/7 availability']
  }
]

function SolutionScene({ onNext }) {
  const { theme } = useTheme()
  const isDark = theme === 'dark'

  return (
    <div className="scene !py-6">
      <div className="max-w-7xl mx-auto w-full">
        {/* Header */}
        <motion.div
          className="text-center mb-12"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <span className={`text-eyebrow text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            The Solution
          </span>
          <h2 className={`text-headline text-5xl md:text-6xl font-extrabold mt-2 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Elastic Operational Data Store
          </h2>
          <p className={`text-body text-lg mt-4 max-w-3xl mx-auto ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            A unified platform that brings together data, analytics, and AI capabilities
          </p>
        </motion.div>

        {/* Solutions Grid */}
        <div className="grid md:grid-cols-2 gap-6 mb-8">
          {solutions.map((solution, index) => (
            <motion.div
              key={solution.title}
              className={`rounded-2xl p-8 border ${
                isDark ? 'bg-white/5 border-white/10' : 'bg-white/60 border-elastic-dev-blue/10'
              }`}
              initial={{ opacity: 0, x: index % 2 === 0 ? -20 : 20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.1 + index * 0.1 }}
              whileHover={{ scale: 1.02 }}
            >
              <div className="flex items-start gap-4 mb-4">
                <div 
                  className="w-14 h-14 rounded-xl flex items-center justify-center flex-shrink-0"
                  style={{ backgroundColor: `${solution.color}20` }}
                >
                  <FontAwesomeIcon 
                    icon={solution.icon} 
                    className="text-2xl"
                    style={{ color: solution.color }}
                  />
                </div>
                <div className="flex-1">
                  <h3 className={`text-2xl font-bold mb-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                    {solution.title}
                  </h3>
                  <p className={`text-base mb-4 ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                    {solution.description}
                  </p>
                  <ul className="space-y-2">
                    {solution.benefits.map((benefit, idx) => (
                      <li key={idx} className={`flex items-center gap-2 text-sm ${
                        isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'
                      }`}>
                        <div 
                          className="w-1.5 h-1.5 rounded-full"
                          style={{ backgroundColor: solution.color }}
                        />
                        {benefit}
                      </li>
                    ))}
                  </ul>
                </div>
              </div>
            </motion.div>
          ))}
        </div>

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
            See It In Action
          </button>
        </motion.div>
      </div>
    </div>
  )
}

export default SolutionScene
