import { motion } from 'framer-motion'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import {
  faTicket,
  faFileContract,
  faBook,
} from '@fortawesome/free-solid-svg-icons'

const dataSets = [
  {
    id: 'tickets',
    name: 'Ticketing System',
    index: 'ods-tickets',
    icon: faTicket,
    color: '#0B64DD',
    records: '5,000',
    description: 'IT service tickets over 30 days',
    categories: ['Hardware', 'Software', 'Network', 'Access', 'Other'],
    useCases: ['Analytics dashboard', 'Ticket submission chatbot', 'Trend analysis'],
  },
  {
    id: 'contracts',
    name: 'Procurement & Contracts',
    index: 'ods-contracts',
    icon: faFileContract,
    color: '#F04E98',
    records: '3,000',
    description: 'NY State active contracts',
    categories: ['Vendor', 'Agency', 'Amount', 'Category'],
    useCases: ['Contract search', 'Procurement chatbot', 'Vendor analytics'],
  },
  {
    id: 'procurement-kb',
    name: 'Procurement Knowledge Base',
    index: 'ods-procurement-kb',
    icon: faBook,
    color: '#FEC514',
    records: null,
    description: 'Policy and process documentation',
    categories: ['Vendor registration', 'Bid protests', 'MWBE', 'Oversight'],
    useCases: ['Policy search', 'Procurement assistant', 'Self-service'],
  },
  {
    id: 'knowledge-base',
    name: 'Internal Documentation',
    index: 'ods-knowledge-base',
    icon: faBook,
    color: '#48EFCF',
    records: null,
    description: 'FAQ and self-service content',
    categories: ['Password reset', 'Account unlock', 'Hardware', 'Software'],
    useCases: ['Ticket deflection', 'Self-service chatbot', 'Instant answers'],
  },
]

function DataSetsScene() {
  const { theme } = useTheme()
  const isDark = theme === 'dark'

  return (
    <div className="scene !py-6">
      <div className="max-w-7xl mx-auto w-full">
        {/* Header */}
        <motion.div
          className="text-center mb-10"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <span className={`text-eyebrow text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            ODS Data
          </span>
          <h2 className={`text-headline text-4xl md:text-5xl font-extrabold mt-2 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Data Sets Summary
          </h2>
          <p className={`text-body text-base mt-3 max-w-2xl mx-auto ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            Unified operational data in Elasticsearch — ticketing, procurement, and knowledge bases
          </p>
        </motion.div>

        {/* Data Sets — single row */}
        <div className="grid grid-cols-4 gap-4 max-w-6xl mx-auto">
          {dataSets.map((ds, index) => (
            <motion.div
              key={ds.id}
              className={`rounded-xl p-4 border ${
                isDark ? 'bg-white/5 border-white/10' : 'bg-white/60 border-elastic-dev-blue/10'
              }`}
              initial={{ opacity: 0, y: 16 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.05 + index * 0.08 }}
              whileHover={{ scale: 1.02 }}
            >
              <div className="flex items-start gap-3 mb-3">
                <div
                  className="w-11 h-11 rounded-lg flex items-center justify-center shrink-0"
                  style={{ backgroundColor: `${ds.color}20` }}
                >
                  <FontAwesomeIcon icon={ds.icon} className="text-lg" style={{ color: ds.color }} />
                </div>
                <div className="flex-1 min-w-0">
                  <h3 className={`text-lg font-bold ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                    {ds.name}
                  </h3>
                  <code className={`text-xs font-mono ${isDark ? 'text-white/50' : 'text-elastic-dev-blue/50'}`}>
                    {ds.index}
                  </code>
                </div>
              </div>
              <p className={`text-sm mb-3 ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                {ds.description}
              </p>
              {ds.records && (
                <div className="flex items-center gap-2 mb-3">
                  <span
                    className={`text-xs font-semibold px-2 py-0.5 rounded ${isDark ? 'bg-white/10' : 'bg-elastic-dev-blue/10'}`}
                    style={{ color: ds.color }}
                  >
                    {ds.records} records
                  </span>
                </div>
              )}
              <div className="space-y-1.5">
                <p className={`text-[10px] font-semibold uppercase tracking-wider ${isDark ? 'text-white/40' : 'text-elastic-dev-blue/40'}`}>
                  Categories
                </p>
                <p className={`text-xs ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                  {ds.categories.join(' • ')}
                </p>
              </div>
              <div className="mt-3 pt-3 border-t border-white/5">
                <p className={`text-[10px] font-semibold uppercase tracking-wider mb-1 ${isDark ? 'text-white/40' : 'text-elastic-dev-blue/40'}`}>
                  Use cases
                </p>
                <p className={`text-xs ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                  {ds.useCases.join(', ')}
                </p>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default DataSetsScene
