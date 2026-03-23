import { motion } from 'framer-motion'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { 
  faTicket, 
  faRobot, 
  faFileContract, 
  faComments,
  faShieldHalved,
  faUser,
  faUserTie,
  faUserGroup
} from '@fortawesome/free-solid-svg-icons'

const dataNodes = [
  { id: 'ticketing', label: 'Ticketing Data', icon: faTicket, color: '#0B64DD' },
  { id: 'public-chatbot', label: 'Public Chatbot', icon: faRobot, color: '#48EFCF' },
  { id: 'contracts', label: 'Contracts Data', icon: faFileContract, color: '#F04E98' },
  { id: 'procurement', label: 'Procurement Chat', icon: faComments, color: '#FEC514' },
  { id: 'security', label: 'Security Data', icon: faShieldHalved, color: '#FF957D' },
]

const userNodes = [
  { id: 'agency-staff', label: 'Agency Staff', icon: faUserGroup },
  { id: 'analysts', label: 'Analysts', icon: faUserTie },
  { id: 'public', label: 'Public Citizens', icon: faUser },
]

function Connector({ color, isDark, delay = 0 }) {
  return (
    <motion.div
      className="w-px flex-1 min-h-[20px]"
      style={{ backgroundColor: color || (isDark ? 'rgba(255,255,255,0.15)' : 'rgba(0,0,0,0.08)') }}
      initial={{ scaleY: 0 }}
      animate={{ scaleY: 1 }}
      transition={{ delay, duration: 0.4 }}
    />
  )
}

function ODSArchitectureScene() {
  const { theme } = useTheme()
  const isDark = theme === 'dark'

  return (
    <div className="scene !py-4">
      <div className="max-w-6xl mx-auto w-full h-full flex flex-col">
        {/* Header */}
        <motion.div
          className="text-center mb-4"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <span className={`text-eyebrow text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            Architecture
          </span>
          <h2 className={`text-headline text-4xl md:text-5xl font-extrabold mt-2 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Operational Data Store
          </h2>
          <p className={`text-body text-base mt-3 max-w-2xl mx-auto ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            Elastic is the central hub — users access every capability through a single platform
          </p>
        </motion.div>

        {/* ════════════ TOPOLOGY ════════════ */}
        <div className="flex-1 flex flex-col items-center justify-center gap-0 max-w-5xl mx-auto w-full">

          {/* ── ROW 1: Elastic Central Hub ── */}
          <motion.div
            className="flex flex-col items-center"
            initial={{ scale: 0, opacity: 0 }}
            animate={{ scale: 1, opacity: 1 }}
            transition={{ delay: 0.15, type: 'spring', stiffness: 200 }}
          >
            <div
              className={`w-24 h-24 rounded-full flex flex-col items-center justify-center border-2 shadow-lg ${
                isDark
                  ? 'bg-elastic-teal/10 border-elastic-teal shadow-elastic-teal/10'
                  : 'bg-elastic-blue/10 border-elastic-blue shadow-elastic-blue/10'
              }`}
            >
              <img
                src="/logo-elastic-glyph-color.png"
                alt="Elastic"
                className="w-12 h-12 object-contain"
              />
            </div>
            <span className={`text-sm font-bold mt-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
              Elastic
            </span>
            <span className={`text-[10px] ${isDark ? 'text-white/50' : 'text-elastic-dev-blue/50'}`}>
              Central Hub
            </span>
          </motion.div>

          {/* ── Single connector from Elastic down ── */}
          <Connector isDark={isDark} delay={0.25} />

          {/* ── Layer divider: Data & AI ── */}
          <motion.div
            className="flex items-center gap-3 w-full px-4 py-1"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.3 }}
          >
            <div className={`flex-1 border-t border-dashed ${isDark ? 'border-white/15' : 'border-black/8'}`} />
            <span className={`text-[9px] uppercase tracking-[0.2em] font-semibold whitespace-nowrap ${isDark ? 'text-white/40' : 'text-elastic-dev-blue/40'}`}>
              Data &amp; AI Layer
            </span>
            <div className={`flex-1 border-t border-dashed ${isDark ? 'border-white/15' : 'border-black/8'}`} />
          </motion.div>

          {/* ── ROW 2: Data & AI nodes ── */}
          <div className="flex items-start justify-center gap-3 md:gap-6 w-full py-3">
            {dataNodes.map((node, i) => (
              <motion.div
                key={node.id}
                className="flex flex-col items-center flex-1 max-w-[120px]"
                initial={{ scale: 0, opacity: 0 }}
                animate={{ scale: 1, opacity: 1 }}
                transition={{ delay: 0.35 + i * 0.07, type: 'spring', stiffness: 180 }}
              >
                {/* Connector from divider to node */}
                <Connector color={`${node.color}40`} isDark={isDark} delay={0.3 + i * 0.07} />

                <div
                  className={`w-14 h-14 rounded-full flex items-center justify-center border-2 ${
                    isDark ? 'bg-white/[0.04]' : 'bg-white'
                  }`}
                  style={{ borderColor: node.color }}
                >
                  <FontAwesomeIcon
                    icon={node.icon}
                    className="text-xl"
                    style={{ color: node.color }}
                  />
                </div>
                <span
                  className={`text-[11px] font-semibold mt-2 text-center leading-tight ${
                    isDark ? 'text-white/90' : 'text-elastic-dev-blue/90'
                  }`}
                >
                  {node.label}
                </span>

                {/* Connector from node down to next layer */}
                <Connector color={`${node.color}25`} isDark={isDark} delay={0.5 + i * 0.07} />
              </motion.div>
            ))}
          </div>

          {/* ── Layer divider: Access ── */}
          <motion.div
            className="flex items-center gap-3 w-full px-4 py-1"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ delay: 0.6 }}
          >
            <div className={`flex-1 border-t border-dashed ${isDark ? 'border-white/15' : 'border-black/8'}`} />
            <span className={`text-[9px] uppercase tracking-[0.2em] font-semibold whitespace-nowrap ${isDark ? 'text-white/40' : 'text-elastic-dev-blue/40'}`}>
              Access Layer
            </span>
            <div className={`flex-1 border-t border-dashed ${isDark ? 'border-white/15' : 'border-black/8'}`} />
          </motion.div>

          {/* ── ROW 3: User personas ── */}
          <div className="flex items-start justify-center gap-8 md:gap-16 w-full py-3">
            {userNodes.map((user, i) => (
              <motion.div
                key={user.id}
                className="flex flex-col items-center"
                initial={{ scale: 0, opacity: 0 }}
                animate={{ scale: 1, opacity: 1 }}
                transition={{ delay: 0.65 + i * 0.08, type: 'spring', stiffness: 180 }}
              >
                {/* Connector down to node */}
                <Connector isDark={isDark} delay={0.6 + i * 0.08} />

                <div
                  className={`w-12 h-12 rounded-full flex items-center justify-center border-2 ${
                    isDark ? 'bg-white/[0.04] border-white/20' : 'bg-white border-elastic-dev-blue/20'
                  }`}
                >
                  <FontAwesomeIcon
                    icon={user.icon}
                    className={`text-lg ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}
                  />
                </div>
                <span className={`text-[11px] font-semibold mt-2 text-center ${isDark ? 'text-white/80' : 'text-elastic-dev-blue/80'}`}>
                  {user.label}
                </span>
              </motion.div>
            ))}
          </div>

        </div>
      </div>
    </div>
  )
}

export default ODSArchitectureScene
