import { useState, useEffect, useCallback } from 'react'
import { Analytics } from "@vercel/analytics/react"
import { AnimatePresence, motion } from 'framer-motion'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { faSun, faMoon } from '@fortawesome/free-solid-svg-icons'
import { useTheme } from './context/ThemeContext'
import ErrorBoundary from './components/ErrorBoundary'
import ODSHeroScene from './scenes/ODSHeroScene'
import ProblemScene from './scenes/ProblemScene'
import SolutionScene from './scenes/SolutionScene'
import ODSArchitectureScene from './scenes/ODSArchitectureScene'
import ODSArchitectureHorizontalScene from './scenes/ODSArchitectureHorizontalScene'
import DataMeshScene from './scenes/DataMeshScene'
import DataMeshArchitectureScene from './scenes/DataMeshArchitectureScene'
import ODSArchitectureMeshScene from './scenes/ODSArchitectureMeshScene'
import DataSetsScene from './scenes/DataSetsScene'
import ODSDemoScene from './scenes/ODSDemoScene'
import DualChatbotScene from './scenes/DualChatbotScene'
import WorkflowsScene from './scenes/WorkflowsScene'
import ProcurementSearchScene from './scenes/ProcurementSearchScene'
import ProcurementChatScene from './scenes/ProcurementChatScene'
import ProcurementChatWithReasoningScene from './scenes/ProcurementChatWithReasoningScene'
import MetricsScene from './scenes/MetricsScene'
import NextStepsScene from './scenes/NextStepsScene'
import Navigation from './components/Navigation'
import ProgressBar from './components/ProgressBar'
import SceneSettings, { useEnabledScenes } from './components/SceneSettings'

// ODS Demo Presentation - Scene configuration
const scenes = [
  { id: 'hero', component: ODSHeroScene, title: 'Introduction', hideFromAgenda: true },
  { id: 'problem', component: ProblemScene, title: 'The Challenge', description: 'Why Operational Data Store?', duration: '5 min' },
  { id: 'solution', component: SolutionScene, title: 'The Solution', description: 'Elastic ODS Platform', duration: '5 min' },
  { id: 'ods-architecture', component: ODSArchitectureScene, title: 'ODS Architecture', description: 'Data mesh, RBAC, cross-cluster, multi-tenant', duration: '5 min' },
  { id: 'ods-architecture-wide', component: ODSArchitectureHorizontalScene, title: 'ODS Architecture (Wide)', description: 'Left-to-right topology view', duration: '5 min' },
  { id: 'data-mesh', component: DataMeshScene, title: 'Data Mesh', description: 'From chaos to clarity', duration: '10 min' },
  { id: 'data-mesh-arch', component: DataMeshArchitectureScene, title: 'Data Mesh Architecture', description: 'Query globally, store locally', duration: '3 min' },
  { id: 'ods-mesh', component: ODSArchitectureMeshScene, title: 'ODS Mesh Architecture', description: 'Full-width topology with Elastic styling', duration: '5 min' },
  { id: 'data-sets', component: DataSetsScene, title: 'Data Sets Summary', description: 'Unified operational data in Elasticsearch', duration: '3 min' },
  { id: 'demo', component: ODSDemoScene, title: 'Live Demo', description: 'See it in action', duration: '10 min' },
  { id: 'chatbots', component: DualChatbotScene, title: 'AI Chatbots', description: 'Analytics & Self-Service assistants', duration: '10 min' },
  { id: 'procurement', component: ProcurementSearchScene, title: 'Procurement Search', description: 'NY State contracts search', duration: '5 min' },
  { id: 'procurement-chat', component: ProcurementChatScene, title: 'Procurement Chat', description: 'Ask questions about procurement', duration: '5 min' },
  { id: 'procurement-chat-reasoning', component: ProcurementChatWithReasoningScene, title: 'Procurement Chat (with Reasoning)', description: 'See agent reasoning and tool executions', duration: '5 min' },
  { id: 'workflows', component: WorkflowsScene, title: 'Elastic Workflows', description: 'Automation and email workflows', duration: '5 min' },
  { id: 'metrics', component: MetricsScene, title: 'Key Metrics', description: 'Impact and ROI', duration: '5 min' },
  { id: 'next-steps', component: NextStepsScene, title: 'Next Steps', description: 'Your path forward', duration: '3 min' },
]

// All scenes for configuration
const allScenes = scenes

function App() {
  const { theme, toggleTheme } = useTheme()
  const [currentScene, setCurrentScene] = useState(0)
  const [isReady, setIsReady] = useState(false)
  
  // Scene filtering and ordering
  const { 
    enabledSceneIds, 
    enabledScenes, 
    orderedScenes,
    customDurations,
    toggleScene, 
    updateOrder,
    updateDuration,
    resetToDefault 
  } = useEnabledScenes(allScenes)
  const activeScenes = enabledScenes

  // Ensure component is mounted before rendering animations
  useEffect(() => {
    setIsReady(true)
  }, [])

  // Reset current scene if it's now out of bounds
  useEffect(() => {
    if (currentScene >= activeScenes.length) {
      setCurrentScene(Math.max(0, activeScenes.length - 1))
    }
  }, [activeScenes.length, currentScene])

  const navigateToScene = useCallback((index) => {
    if (index >= 0 && index < activeScenes.length) {
      setCurrentScene(index)
    }
  }, [activeScenes.length])

  const nextScene = useCallback(() => {
    if (currentScene < activeScenes.length - 1) {
      setCurrentScene(prev => prev + 1)
    }
  }, [currentScene, activeScenes.length])

  const prevScene = useCallback(() => {
    if (currentScene > 0) {
      setCurrentScene(prev => prev - 1)
    }
  }, [currentScene])

  useEffect(() => {
    const handleKeyDown = (e) => {
      // Ignore keyboard navigation when typing in input fields
      const activeElement = document.activeElement
      const isTyping = activeElement && (
        activeElement.tagName === 'INPUT' ||
        activeElement.tagName === 'TEXTAREA' ||
        activeElement.isContentEditable
      )
      
      if (isTyping) {
        // Only allow Escape to blur the input
        if (e.key === 'Escape') {
          activeElement.blur()
        }
        return // Don't handle navigation keys while typing
      }

      if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'Enter') {
        e.preventDefault()
        nextScene()
      } else if (e.key === 'ArrowLeft' || e.key === 'Backspace') {
        e.preventDefault()
        prevScene()
      } else if (e.key >= '1' && e.key <= '9') {
        navigateToScene(parseInt(e.key) - 1)
      } else if (e.key === '0') {
        navigateToScene(9) // Scene 10
      }
    }

    window.addEventListener('keydown', handleKeyDown)
    return () => window.removeEventListener('keydown', handleKeyDown)
  }, [nextScene, prevScene, navigateToScene])

  const CurrentSceneComponent = activeScenes[currentScene]?.component || activeScenes[0]?.component

  return (
    <div className={`relative w-full h-screen overflow-hidden transition-colors duration-300 ${
      theme === 'dark' ? 'bg-elastic-dev-blue' : 'bg-elastic-light-grey'
    }`}>
      {/* Background gradient orbs */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none">
        <motion.div 
          className="absolute top-1/4 -left-1/4 w-[600px] h-[600px] rounded-full blur-[120px]"
          animate={{
            backgroundColor: theme === 'dark' ? 'rgba(72, 239, 207, 0.08)' : 'rgba(11, 100, 221, 0.12)'
          }}
          transition={{ duration: 0.5 }}
        />
        <motion.div 
          className="absolute bottom-1/4 -right-1/4 w-[500px] h-[500px] rounded-full blur-[100px]"
          animate={{
            backgroundColor: theme === 'dark' ? 'rgba(240, 78, 152, 0.08)' : 'rgba(240, 78, 152, 0.1)'
          }}
          transition={{ duration: 0.5 }}
        />
        <motion.div 
          className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[800px] rounded-full blur-[150px]"
          animate={{
            backgroundColor: theme === 'dark' ? 'rgba(11, 100, 221, 0.05)' : 'rgba(72, 239, 207, 0.08)'
          }}
          transition={{ duration: 0.5 }}
        />
      </div>

      {/* Grid pattern overlay */}
      <div className={`fixed inset-0 grid-bg pointer-events-none ${theme === 'dark' ? 'opacity-50' : 'opacity-30'}`} />

      {/* Progress bar */}
      <ProgressBar current={currentScene} total={activeScenes.length} />

      {/* Navigation */}
      <Navigation 
        scenes={activeScenes} 
        currentScene={currentScene} 
        onNavigate={navigateToScene}
        onNext={nextScene}
        onPrev={prevScene}
      />

      {/* Theme Toggle Button */}
      <button
        onClick={toggleTheme}
        className={`fixed bottom-4 left-4 z-40 w-8 h-8 rounded-full flex items-center justify-center transition-all shadow-lg ${
          theme === 'dark' 
            ? 'bg-white/10 hover:bg-white/20 text-white/70 hover:text-white' 
            : 'bg-elastic-dev-blue/10 hover:bg-elastic-dev-blue/20 text-elastic-dev-blue/70 hover:text-elastic-dev-blue'
        }`}
        title={theme === 'dark' ? 'Switch to light mode' : 'Switch to dark mode'}
      >
        <FontAwesomeIcon icon={theme === 'dark' ? faSun : faMoon} className="text-sm" />
      </button>

      {/* Scene Settings */}
      <SceneSettings 
        scenes={allScenes}
        enabledSceneIds={enabledSceneIds}
        orderedScenes={orderedScenes}
        customDurations={customDurations}
        onToggle={toggleScene}
        onUpdateOrder={updateOrder}
        onUpdateDuration={updateDuration}
        onReset={resetToDefault}
      />

      {/* Scene content */}
      {isReady && (
        <AnimatePresence mode="wait" initial={false}>
          <motion.div
            key={currentScene}
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.2, ease: 'easeInOut' }}
            className="absolute inset-0 overflow-y-auto"
          >
            <ErrorBoundary key={`error-${currentScene}`} onRetry={() => setCurrentScene(currentScene)}>
              <CurrentSceneComponent onNext={nextScene} scenes={activeScenes} allScenes={orderedScenes} onNavigate={navigateToScene} />
            </ErrorBoundary>
          </motion.div>
        </AnimatePresence>
      )}
      <Analytics />
    </div>
  )
}

export default App
