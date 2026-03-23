import { motion } from 'framer-motion'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faMagnifyingGlass, faArrowUp } from '@fortawesome/free-solid-svg-icons'

function DataMeshArchitectureScene() {
  const { theme } = useTheme()
  const isDark = theme === 'dark'

  return (
    <div className="scene !py-4">
      <div className="max-w-[98%] mx-auto w-full h-full flex flex-col">
        {/* Header */}
        <motion.div
          className="text-center mb-4"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <span className={`text-eyebrow text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            Elastic Data Mesh
          </span>
          <h2 className={`text-headline text-3xl md:text-4xl font-extrabold mt-1 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Query globally, <span className="gradient-text">store locally</span>
          </h2>
          <p className={`text-base mt-2 max-w-2xl mx-auto ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
            Search across sites without copying data — Cross-Cluster Search connects Elastic deployments
          </p>
        </motion.div>

        {/* Original Data Mesh Architecture — Site 1 → Site 2 → Site N */}
        <div className="flex-1 flex items-center justify-center min-h-0">
          <div className="relative w-full max-w-5xl h-[55vh] min-h-[320px]">
            {/* Connection lines */}
            <svg className="absolute inset-0 w-full h-full overflow-visible" preserveAspectRatio="none">
              <defs>
                <marker id="arrowTealL" markerWidth="5" markerHeight="5" refX="0" refY="2.5" orient="auto">
                  <path d="M5,0 L0,2.5 L5,5" fill="none" stroke="#48EFCF" strokeWidth="1" />
                </marker>
                <marker id="arrowTealR" markerWidth="5" markerHeight="5" refX="5" refY="2.5" orient="auto">
                  <path d="M0,0 L5,2.5 L0,5" fill="none" stroke="#48EFCF" strokeWidth="1" />
                </marker>
                <marker id="arrowPinkL" markerWidth="5" markerHeight="5" refX="0" refY="2.5" orient="auto">
                  <path d="M5,0 L0,2.5 L5,5" fill="none" stroke="#F04E98" strokeWidth="1" />
                </marker>
                <marker id="arrowPinkR" markerWidth="5" markerHeight="5" refX="5" refY="2.5" orient="auto">
                  <path d="M0,0 L5,2.5 L0,5" fill="none" stroke="#F04E98" strokeWidth="1" />
                </marker>
                <marker id="arrowYellowL" markerWidth="5" markerHeight="5" refX="0" refY="2.5" orient="auto">
                  <path d="M5,0 L0,2.5 L5,5" fill="none" stroke="#FEC514" strokeWidth="1" />
                </marker>
                <marker id="arrowYellowR" markerWidth="5" markerHeight="5" refX="5" refY="2.5" orient="auto">
                  <path d="M0,0 L5,2.5 L0,5" fill="none" stroke="#FEC514" strokeWidth="1" />
                </marker>
              </defs>
              <motion.line x1="22%" y1="35%" x2="44%" y2="35%" stroke="#48EFCF" strokeWidth="2" markerStart="url(#arrowTealL)" markerEnd="url(#arrowTealR)" initial={{ pathLength: 0, opacity: 0 }} animate={{ pathLength: 1, opacity: 1 }} transition={{ delay: 0.2, duration: 0.5 }} />
              <motion.line x1="22%" y1="38.5%" x2="44%" y2="38.5%" stroke="#F04E98" strokeWidth="2" markerStart="url(#arrowPinkL)" markerEnd="url(#arrowPinkR)" initial={{ pathLength: 0, opacity: 0 }} animate={{ pathLength: 1, opacity: 1 }} transition={{ delay: 0.3, duration: 0.5 }} />
              <motion.line x1="22%" y1="41.5%" x2="44%" y2="41.5%" stroke="#FEC514" strokeWidth="2" markerStart="url(#arrowYellowL)" markerEnd="url(#arrowYellowR)" initial={{ pathLength: 0, opacity: 0 }} animate={{ pathLength: 1, opacity: 1 }} transition={{ delay: 0.4, duration: 0.5 }} />
              <motion.line x1="56%" y1="35%" x2="78%" y2="35%" stroke="#48EFCF" strokeWidth="2" markerStart="url(#arrowTealL)" markerEnd="url(#arrowTealR)" initial={{ pathLength: 0, opacity: 0 }} animate={{ pathLength: 1, opacity: 1 }} transition={{ delay: 0.35, duration: 0.5 }} />
              <motion.line x1="56%" y1="38.5%" x2="78%" y2="38.5%" stroke="#F04E98" strokeWidth="2" markerStart="url(#arrowPinkL)" markerEnd="url(#arrowPinkR)" initial={{ pathLength: 0, opacity: 0 }} animate={{ pathLength: 1, opacity: 1 }} transition={{ delay: 0.45, duration: 0.5 }} />
              <motion.line x1="56%" y1="41.5%" x2="78%" y2="41.5%" stroke="#FEC514" strokeWidth="2" markerStart="url(#arrowYellowL)" markerEnd="url(#arrowYellowR)" initial={{ pathLength: 0, opacity: 0 }} animate={{ pathLength: 1, opacity: 1 }} transition={{ delay: 0.55, duration: 0.5 }} />
            </svg>

            {/* Dashed dividers */}
            <div className="absolute w-px h-3/4 top-[15%]" style={{ left: '33.33%', borderLeft: '2px dashed', borderColor: isDark ? 'rgba(255,255,255,0.15)' : 'rgba(0,0,0,0.1)' }} />
            <div className="absolute w-px h-3/4 top-[15%]" style={{ left: '66.66%', borderLeft: '2px dashed', borderColor: isDark ? 'rgba(255,255,255,0.15)' : 'rgba(0,0,0,0.1)' }} />

            {/* Search icons above dividers */}
            <motion.div className="absolute" style={{ left: '30%', top: '2%' }} initial={{ opacity: 0, scale: 0 }} animate={{ opacity: 1, scale: 1 }} transition={{ delay: 0.5 }}>
              <div className={`w-10 h-10 rounded-lg border flex items-center justify-center ${isDark ? 'bg-white/5 border-white/20' : 'bg-white border-gray-200'}`}>
                <FontAwesomeIcon icon={faMagnifyingGlass} className={`text-base ${isDark ? 'text-white/50' : 'text-gray-400'}`} />
              </div>
            </motion.div>
            <motion.div className="absolute -translate-x-1/2" style={{ left: '66%', top: '2%' }} initial={{ opacity: 0, scale: 0 }} animate={{ opacity: 1, scale: 1 }} transition={{ delay: 0.6 }}>
              <div className={`w-10 h-10 rounded-lg border flex items-center justify-center ${isDark ? 'bg-white/5 border-white/20' : 'bg-white border-gray-200'}`}>
                <FontAwesomeIcon icon={faMagnifyingGlass} className={`text-base ${isDark ? 'text-white/50' : 'text-gray-400'}`} />
              </div>
            </motion.div>

            {/* Site 1 */}
            <motion.div className="absolute flex flex-col items-center" style={{ left: '6%', top: '20%' }} initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.1 }}>
              <img src="/logo-elastic-glyph-color.png" alt="Elastic" className="w-24 h-24 md:w-28 md:h-28 object-contain" />
              <motion.div className="my-2" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.3 }}>
                <FontAwesomeIcon icon={faArrowUp} className={`text-lg ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`} />
              </motion.div>
              <div className="w-20 h-12 md:w-24 md:h-14 relative" style={{ transform: 'perspective(150px) rotateX(35deg)' }}>
                <div className="absolute inset-0 grid grid-cols-4 gap-0.5">
                  {Array.from({ length: 16 }).map((_, i) => (
                    <div key={i} className="w-full h-2.5 border border-elastic-teal/50 bg-elastic-teal/10" />
                  ))}
                </div>
              </div>
              <span className={`mt-3 text-sm md:text-base font-medium ${isDark ? 'text-white/80' : 'text-elastic-dev-blue/80'}`}>Site 1</span>
            </motion.div>

            {/* Site 2 */}
            <motion.div className="absolute flex flex-col items-center" style={{ left: '41%', top: '20%' }} initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.15 }}>
              <img src="/logo-elastic-glyph-color.png" alt="Elastic" className="w-24 h-24 md:w-28 md:h-28 object-contain" />
              <motion.div className="my-2" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.35 }}>
                <FontAwesomeIcon icon={faArrowUp} className="text-elastic-pink text-lg" />
              </motion.div>
              <div className="w-20 h-12 md:w-24 md:h-14 relative" style={{ transform: 'perspective(150px) rotateX(35deg)' }}>
                <div className="absolute inset-0 grid grid-cols-4 gap-0.5">
                  {Array.from({ length: 16 }).map((_, i) => (
                    <div key={i} className="w-full h-2.5 border border-elastic-pink/50 bg-elastic-pink/10" />
                  ))}
                </div>
              </div>
              <span className={`mt-3 text-sm md:text-base font-medium ${isDark ? 'text-white/80' : 'text-elastic-dev-blue/80'}`}>Site 2</span>
            </motion.div>

            {/* Site N */}
            <motion.div className="absolute flex flex-col items-center" style={{ left: '76%', top: '20%' }} initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ delay: 0.2 }}>
              <img src="/logo-elastic-glyph-color.png" alt="Elastic" className="w-24 h-24 md:w-28 md:h-28 object-contain" />
              <motion.div className="my-2" initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ delay: 0.4 }}>
                <FontAwesomeIcon icon={faArrowUp} className="text-elastic-yellow text-lg" />
              </motion.div>
              <div className="w-20 h-12 md:w-24 md:h-14 relative" style={{ transform: 'perspective(150px) rotateX(35deg)' }}>
                <div className="absolute inset-0 grid grid-cols-4 gap-0.5">
                  {Array.from({ length: 16 }).map((_, i) => (
                    <div key={i} className="w-full h-2.5 border border-elastic-yellow/50 bg-elastic-yellow/10" />
                  ))}
                </div>
              </div>
              <span className={`mt-3 text-sm md:text-base font-medium ${isDark ? 'text-white/80' : 'text-elastic-dev-blue/80'}`}>Site <span className="italic">N</span></span>
            </motion.div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default DataMeshArchitectureScene
