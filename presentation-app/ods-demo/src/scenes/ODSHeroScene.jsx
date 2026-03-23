import { motion } from 'framer-motion'
import { useState } from 'react'
import { useTheme } from '../context/ThemeContext'

function ODSHeroScene({ onNext }) {
  const { theme } = useTheme()
  const isDark = theme === 'dark'

  return (
    <div className="scene">
      <div className="max-w-7xl mx-auto w-full h-full flex flex-col items-center justify-center">
        <motion.div
          className="text-center"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
        >
          <span className={`text-eyebrow text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            New York State
          </span>
          <h1 className={`text-headline text-6xl md:text-7xl font-extrabold mt-4 mb-6 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Operational Data Store
          </h1>
          <p className={`text-body text-2xl md:text-3xl font-light max-w-4xl mx-auto ${isDark ? 'text-white/80' : 'text-elastic-dev-blue/80'}`}>
            Unified Data Platform Powered by Elasticsearch & AI
          </p>
        </motion.div>

        <motion.div
          className="mt-12 flex gap-4"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.3, duration: 0.6 }}
        >
          <motion.button
            onClick={onNext}
            className={`px-8 py-4 rounded-xl font-semibold text-lg transition-all ${
              isDark 
                ? 'bg-elastic-teal text-elastic-dev-blue hover:bg-elastic-teal/90' 
                : 'bg-elastic-blue text-white hover:bg-elastic-blue/90'
            }`}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            Get Started
          </motion.button>
        </motion.div>
      </div>
    </div>
  )
}

export default ODSHeroScene
