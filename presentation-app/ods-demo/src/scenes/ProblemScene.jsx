import { motion } from 'framer-motion'
import { useState } from 'react'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { 
  faDatabase, 
  faChartLine, 
  faExclamationTriangle,
  faClock,
  faDollarSign,
  faUsers
} from '@fortawesome/free-solid-svg-icons'

const problems = [
  {
    id: 'silos',
    title: 'Data Silos',
    description: 'Data scattered across multiple systems',
    icon: faDatabase,
    color: '#F04E98',
    impact: 'Limited visibility across operations'
  },
  {
    id: 'analytics',
    title: 'Complex Analytics',
    description: 'Difficult to query and analyze data',
    icon: faChartLine,
    color: '#0B64DD',
    impact: 'Slow decision-making'
  },
  {
    id: 'time',
    title: 'Time to Insight',
    description: 'Manual data gathering and analysis',
    icon: faClock,
    color: '#48EFCF',
    impact: 'Delayed responses to issues'
  },
  {
    id: 'cost',
    title: 'High Costs',
    description: 'Multiple tools and data duplication',
    icon: faDollarSign,
    color: '#FEC514',
    impact: 'Increased operational expenses'
  }
]

function ProblemScene({ onNext }) {
  const { theme } = useTheme()
  const isDark = theme === 'dark'
  const [activeProblem, setActiveProblem] = useState(0)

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
            The Challenge
          </span>
          <h2 className={`text-headline text-5xl md:text-6xl font-extrabold mt-2 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Why Operational Data Store?
          </h2>
          <p className={`text-body text-lg mt-4 max-w-3xl mx-auto ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            Government agencies face unique challenges managing operational data across multiple systems
          </p>
        </motion.div>

        {/* Problems Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          {problems.map((problem, index) => (
            <motion.div
              key={problem.id}
              className={`relative rounded-2xl p-6 cursor-pointer transition-all ${
                activeProblem === index
                  ? isDark ? 'bg-white/10 border-2 border-white/20' : 'bg-white border-2 border-elastic-blue/30'
                  : isDark ? 'bg-white/5 border border-white/10 hover:bg-white/8' : 'bg-white/60 border border-elastic-dev-blue/10 hover:bg-white/80'
              }`}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.1 + index * 0.05 }}
              onClick={() => setActiveProblem(index)}
              whileHover={{ scale: 1.02, y: -2 }}
              whileTap={{ scale: 0.98 }}
            >
              {/* Icon */}
              <div className="mb-4">
                <div 
                  className="w-12 h-12 rounded-xl flex items-center justify-center"
                  style={{ backgroundColor: `${problem.color}20` }}
                >
                  <FontAwesomeIcon 
                    icon={problem.icon} 
                    className="text-2xl"
                    style={{ color: problem.color }}
                  />
                </div>
              </div>

              {/* Title & Description */}
              <h3 className={`text-xl font-bold mb-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                {problem.title}
              </h3>
              <p className={`text-sm mb-3 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                {problem.description}
              </p>
              <p className={`text-xs font-medium ${isDark ? 'text-white/50' : 'text-elastic-dev-blue/50'}`}>
                {problem.impact}
              </p>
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
            See the Solution
          </button>
        </motion.div>
      </div>
    </div>
  )
}

export default ProblemScene
