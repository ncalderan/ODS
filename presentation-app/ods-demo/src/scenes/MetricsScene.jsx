import { motion } from 'framer-motion'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { 
  faTicket, 
  faRobot, 
  faClock,
  faChartLine,
  faArrowUp,
  faArrowDown
} from '@fortawesome/free-solid-svg-icons'

const metrics = [
  {
    label: 'Tickets Analyzed',
    value: '50,000+',
    icon: faTicket,
    color: '#0B64DD',
    trend: '+15%',
    trendUp: true
  },
  {
    label: 'Chatbot Deflection',
    value: '60%+',
    icon: faRobot,
    color: '#48EFCF',
    trend: '+25%',
    trendUp: true
  },
  {
    label: 'Avg Response Time',
    value: '<5s',
    icon: faClock,
    color: '#F04E98',
    trend: '-40%',
    trendUp: false
  },
  {
    label: 'Data Sources',
    value: '2+',
    icon: faChartLine,
    color: '#FEC514',
    trend: 'Growing',
    trendUp: true
  }
]

function MetricsScene({ onNext }) {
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
            Impact
          </span>
          <h2 className={`text-headline text-5xl md:text-6xl font-extrabold mt-2 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Key Performance Metrics
          </h2>
          <p className={`text-body text-lg mt-4 max-w-3xl mx-auto ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            Real results from the Operational Data Store implementation
          </p>
        </motion.div>

        {/* Metrics Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          {metrics.map((metric, index) => (
            <motion.div
              key={metric.label}
              className={`rounded-2xl p-6 border ${
                isDark ? 'bg-white/5 border-white/10' : 'bg-white/60 border-elastic-dev-blue/10'
              }`}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.1 + index * 0.1 }}
              whileHover={{ scale: 1.05 }}
            >
              <div className="flex items-center justify-between mb-4">
                <div 
                  className="w-12 h-12 rounded-xl flex items-center justify-center"
                  style={{ backgroundColor: `${metric.color}20` }}
                >
                  <FontAwesomeIcon 
                    icon={metric.icon} 
                    className="text-xl"
                    style={{ color: metric.color }}
                  />
                </div>
                <div className={`flex items-center gap-1 text-sm font-semibold ${
                  metric.trendUp 
                    ? isDark ? 'text-elastic-teal' : 'text-green-600'
                    : isDark ? 'text-red-400' : 'text-red-600'
                }`}>
                  <FontAwesomeIcon 
                    icon={metric.trendUp ? faArrowUp : faArrowDown} 
                    className="text-xs"
                  />
                  {metric.trend}
                </div>
              </div>
              <div className={`text-4xl font-bold mb-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                {metric.value}
              </div>
              <div className={`text-sm ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                {metric.label}
              </div>
            </motion.div>
          ))}
        </div>

        {/* ROI Section */}
        <motion.div
          className={`rounded-2xl p-8 border mb-8 ${
            isDark ? 'bg-gradient-to-r from-elastic-blue/20 to-elastic-teal/20 border-white/10' : 'bg-gradient-to-r from-elastic-blue/10 to-elastic-teal/10 border-elastic-blue/20'
          }`}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.6 }}
        >
          <h3 className={`text-2xl font-bold mb-4 text-center ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
            Return on Investment
          </h3>
          <div className="grid md:grid-cols-3 gap-6 text-center">
            <div>
              <div className={`text-3xl font-bold mb-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                50-70%
              </div>
              <div className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                Ticket Volume Reduction
              </div>
            </div>
            <div>
              <div className={`text-3xl font-bold mb-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                1,200+
              </div>
              <div className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                Hours Saved Monthly
              </div>
            </div>
            <div>
              <div className={`text-3xl font-bold mb-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                24/7
              </div>
              <div className={`text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                Self-Service Availability
              </div>
            </div>
          </div>
        </motion.div>

        {/* CTA */}
        <motion.div
          className="text-center"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.8 }}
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
            Next Steps
          </button>
        </motion.div>
      </div>
    </div>
  )
}

export default MetricsScene
