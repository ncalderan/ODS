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
  faUserGroup,
  faArrowRight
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

function HLine({ color, isDark, delay = 0 }) {
  return (
    <motion.div
      className="h-[2px] flex-1 min-w-[24px] rounded-full"
      style={{ backgroundColor: color || (isDark ? 'rgba(255,255,255,0.15)' : 'rgba(0,0,0,0.1)') }}
      initial={{ scaleX: 0 }}
      animate={{ scaleX: 1 }}
      transition={{ delay, duration: 0.4 }}
    />
  )
}

function ODSArchitectureHorizontalScene() {
  const { theme } = useTheme()
  const isDark = theme === 'dark'

  return (
    <div className="scene !py-4">
      <div className="max-w-[98%] mx-auto w-full h-full flex flex-col">
        {/* Header */}
        <motion.div
          className="text-center mb-6"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <span className={`text-eyebrow text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            Architecture
          </span>
          <h2 className={`text-headline text-3xl md:text-4xl font-extrabold mt-1 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Operational Data Store <span className="gradient-text">with Elastic</span>
          </h2>
        </motion.div>

        {/* ════════════ HORIZONTAL TOPOLOGY ════════════ */}
        <div className="flex-1 flex items-center justify-center w-full">
          <div className="flex items-center gap-0 w-full">

            {/* ── COLUMN 1: Users ── */}
            <motion.div
              className="flex flex-col items-center gap-4 shrink-0"
              initial={{ opacity: 0, x: -30 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.15 }}
            >
              <span className={`text-[9px] uppercase tracking-[0.15em] font-semibold mb-1 ${isDark ? 'text-white/40' : 'text-elastic-dev-blue/40'}`}>
                Access
              </span>
              {userNodes.map((user, i) => (
                <motion.div
                  key={user.id}
                  className="flex items-center gap-3"
                  initial={{ opacity: 0, x: -20 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.2 + i * 0.08 }}
                >
                  <div
                    className={`w-12 h-12 rounded-full flex items-center justify-center border-2 shrink-0 ${
                      isDark ? 'bg-white/[0.04] border-white/20' : 'bg-white border-elastic-dev-blue/20'
                    }`}
                  >
                    <FontAwesomeIcon
                      icon={user.icon}
                      className={`text-lg ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}
                    />
                  </div>
                  <span className={`text-xs font-semibold whitespace-nowrap ${isDark ? 'text-white/80' : 'text-elastic-dev-blue/80'}`}>
                    {user.label}
                  </span>
                </motion.div>
              ))}
            </motion.div>

            {/* ── CONNECTOR: Users → Elastic ── */}
            <div className="flex flex-col items-center justify-center self-stretch px-2">
              <HLine isDark={isDark} delay={0.35} />
              <motion.div
                className={`my-1 ${isDark ? 'text-white/20' : 'text-elastic-dev-blue/20'}`}
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                transition={{ delay: 0.4 }}
              >
                <FontAwesomeIcon icon={faArrowRight} className="text-lg" />
              </motion.div>
              <HLine isDark={isDark} delay={0.35} />
            </div>

            {/* ── COLUMN 2: Elastic Central Hub ── */}
            <motion.div
              className="flex flex-col items-center shrink-0 px-4"
              initial={{ scale: 0, opacity: 0 }}
              animate={{ scale: 1, opacity: 1 }}
              transition={{ delay: 0.3, type: 'spring', stiffness: 180 }}
            >
              <div
                className={`w-28 h-28 rounded-full flex flex-col items-center justify-center border-[3px] shadow-xl ${
                  isDark
                    ? 'bg-elastic-teal/10 border-elastic-teal shadow-elastic-teal/20'
                    : 'bg-elastic-blue/10 border-elastic-blue shadow-elastic-blue/15'
                }`}
              >
                <img
                  src="/logo-elastic-glyph-color.png"
                  alt="Elastic"
                  className="w-14 h-14 object-contain"
                />
              </div>
              <span className={`text-base font-bold mt-3 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                Elastic
              </span>
              <span className={`text-[10px] ${isDark ? 'text-white/50' : 'text-elastic-dev-blue/50'}`}>
                Central Hub
              </span>
            </motion.div>

            {/* ── CONNECTOR: Elastic → Data Nodes ── */}
            <div className="flex flex-col items-center justify-center self-stretch px-2">
              <HLine isDark={isDark} delay={0.45} />
              <motion.div
                className={`my-1 ${isDark ? 'text-white/20' : 'text-elastic-dev-blue/20'}`}
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                transition={{ delay: 0.5 }}
              >
                <FontAwesomeIcon icon={faArrowRight} className="text-lg" />
              </motion.div>
              <HLine isDark={isDark} delay={0.45} />
            </div>

            {/* ── COLUMN 3: Data & AI Nodes ── */}
            <motion.div
              className="flex flex-col items-start gap-3 flex-1"
              initial={{ opacity: 0, x: 30 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.4 }}
            >
              <span className={`text-[9px] uppercase tracking-[0.15em] font-semibold mb-0 self-center ${isDark ? 'text-white/40' : 'text-elastic-dev-blue/40'}`}>
                Data &amp; AI Layer
              </span>
              {dataNodes.map((node, i) => (
                <motion.div
                  key={node.id}
                  className="flex items-center gap-3 w-full"
                  initial={{ opacity: 0, x: 20 }}
                  animate={{ opacity: 1, x: 0 }}
                  transition={{ delay: 0.5 + i * 0.07 }}
                >
                  {/* Horizontal line into node */}
                  <motion.div
                    className="h-[2px] w-6 md:w-10 rounded-full shrink-0"
                    style={{ backgroundColor: `${node.color}50` }}
                    initial={{ scaleX: 0 }}
                    animate={{ scaleX: 1 }}
                    transition={{ delay: 0.5 + i * 0.07, duration: 0.3 }}
                  />

                  <div
                    className={`w-11 h-11 rounded-full flex items-center justify-center border-2 shrink-0 ${
                      isDark ? 'bg-white/[0.04]' : 'bg-white'
                    }`}
                    style={{ borderColor: node.color }}
                  >
                    <FontAwesomeIcon
                      icon={node.icon}
                      className="text-base"
                      style={{ color: node.color }}
                    />
                  </div>

                  <div className="flex flex-col min-w-0">
                    <span
                      className={`text-sm font-semibold leading-tight ${
                        isDark ? 'text-white/90' : 'text-elastic-dev-blue/90'
                      }`}
                    >
                      {node.label}
                    </span>
                  </div>
                </motion.div>
              ))}
            </motion.div>

          </div>
        </div>
      </div>
    </div>
  )
}

export default ODSArchitectureHorizontalScene
