import { useState, useEffect, useCallback } from 'react'
import { motion } from 'framer-motion'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import {
  faSearch,
  faFileContract,
  faBuilding,
  faDollarSign,
  faArrowRight,
  faSpinner,
  faExclamationTriangle,
} from '@fortawesome/free-solid-svg-icons'
import { searchContracts, getContractFacets } from '../utils/contractSearchAPI'

function formatCurrency(n) {
  if (n >= 1e6) return `$${(n / 1e6).toFixed(1)}M`
  if (n >= 1e3) return `$${(n / 1e3).toFixed(0)}K`
  return `$${n?.toLocaleString() ?? 0}`
}

function ProcurementSearchScene({ onNext }) {
  const { theme } = useTheme()
  const isDark = theme === 'dark'
  const [query, setQuery] = useState('')
  const [agency, setAgency] = useState('')
  const [category, setCategory] = useState('')
  const [status, setStatus] = useState('active')
  const [facets, setFacets] = useState({ agencies: [], categories: [] })
  const [results, setResults] = useState({ hits: [], total: 0 })
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)
  const [facetsLoaded, setFacetsLoaded] = useState(false)

  const loadFacets = useCallback(async () => {
    try {
      const f = await getContractFacets()
      setFacets(f)
      setFacetsLoaded(true)
    } catch (e) {
      console.warn('Could not load facets:', e)
      setFacetsLoaded(true)
    }
  }, [])

  useEffect(() => {
    loadFacets()
  }, [loadFacets])

  const doSearch = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      const r = await searchContracts({
        query,
        agency: agency || undefined,
        category: category || undefined,
        status,
        size: 15,
      })
      setResults(r)
    } catch (e) {
      setError(e.message || 'Search failed')
      setResults({ hits: [], total: 0 })
    } finally {
      setLoading(false)
    }
  }, [query, agency, category, status])

  useEffect(() => {
    doSearch()
  }, [status])

  return (
    <div className="scene !py-4">
      <div className="max-w-7xl mx-auto w-full">
        {/* Header */}
        <motion.div
          className="text-center mb-6"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <span className={`text-eyebrow text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            NY State ODS
          </span>
          <h2 className={`text-headline text-4xl md:text-5xl font-extrabold mt-2 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Procurement & Contract <span className="gradient-text">Search</span>
          </h2>
          <p className={`text-body text-base mt-3 max-w-2xl mx-auto ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            Search 3,000+ NY State contracts by vendor, agency, category, and amount
          </p>
        </motion.div>

        {/* Search Form */}
        <motion.div
          className={`rounded-2xl p-6 mb-6 border ${
            isDark ? 'bg-white/5 border-white/10' : 'bg-white/80 border-elastic-dev-blue/10'
          }`}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
        >
          <div className="flex flex-wrap gap-4 items-end">
            <div className="flex-1 min-w-[200px]">
              <label className={`block text-xs font-semibold mb-1 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                Search
              </label>
              <div className="relative">
                <FontAwesomeIcon
                  icon={faSearch}
                  className={`absolute left-3 top-1/2 -translate-y-1/2 text-sm ${isDark ? 'text-white/40' : 'text-elastic-dev-blue/40'}`}
                />
                <input
                  type="text"
                  value={query}
                  onChange={(e) => setQuery(e.target.value)}
                  onKeyDown={(e) => e.key === 'Enter' && doSearch()}
                  placeholder="Vendor, agency, description..."
                  className={`w-full pl-10 pr-4 py-2.5 rounded-lg border ${
                    isDark ? 'bg-white/5 border-white/20 text-white placeholder-white/40' : 'bg-white border-elastic-dev-blue/20 text-elastic-dark-ink'
                  }`}
                />
              </div>
            </div>
            <div className="w-48">
              <label className={`block text-xs font-semibold mb-1 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                Agency
              </label>
              <select
                value={agency}
                onChange={(e) => setAgency(e.target.value)}
                className={`w-full px-4 py-2.5 rounded-lg border ${
                  isDark ? 'bg-white/5 border-white/20 text-white' : 'bg-white border-elastic-dev-blue/20 text-elastic-dark-ink'
                }`}
              >
                <option value="">All</option>
                {facets.agencies.map((a) => (
                  <option key={a} value={a}>{a.length > 35 ? a.slice(0, 35) + '…' : a}</option>
                ))}
              </select>
            </div>
            <div className="w-40">
              <label className={`block text-xs font-semibold mb-1 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                Category
              </label>
              <select
                value={category}
                onChange={(e) => setCategory(e.target.value)}
                className={`w-full px-4 py-2.5 rounded-lg border ${
                  isDark ? 'bg-white/5 border-white/20 text-white' : 'bg-white border-elastic-dev-blue/20 text-elastic-dark-ink'
                }`}
              >
                <option value="">All</option>
                {facets.categories.map((c) => (
                  <option key={c} value={c}>{c}</option>
                ))}
              </select>
            </div>
            <div className="w-32">
              <label className={`block text-xs font-semibold mb-1 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                Status
              </label>
              <select
                value={status}
                onChange={(e) => setStatus(e.target.value)}
                className={`w-full px-4 py-2.5 rounded-lg border ${
                  isDark ? 'bg-white/5 border-white/20 text-white' : 'bg-white border-elastic-dev-blue/20 text-elastic-dark-ink'
                }`}
              >
                <option value="active">Active</option>
                <option value="expired">Expired</option>
                <option value="">All</option>
              </select>
            </div>
            <button
              onClick={doSearch}
              disabled={loading}
              className={`px-6 py-2.5 rounded-lg font-semibold flex items-center gap-2 ${
                isDark ? 'bg-elastic-teal text-elastic-dev-blue' : 'bg-elastic-blue text-white'
              }`}
            >
              {loading ? <FontAwesomeIcon icon={faSpinner} spin /> : <FontAwesomeIcon icon={faSearch} />}
              Search
            </button>
          </div>
        </motion.div>

        {/* Error */}
        {error && (
          <motion.div
            className={`rounded-xl p-4 mb-6 flex items-center gap-3 ${
              isDark ? 'bg-red-500/20 border border-red-500/30' : 'bg-red-50 border border-red-200'
            }`}
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
          >
            <FontAwesomeIcon icon={faExclamationTriangle} className="text-red-500" />
            <span className="text-red-700 dark:text-red-300">{error}</span>
          </motion.div>
        )}

        {/* Results */}
        <motion.div
          className={`rounded-2xl border overflow-hidden ${
            isDark ? 'bg-white/5 border-white/10' : 'bg-white/60 border-elastic-dev-blue/10'
          }`}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
        >
          <div className={`px-6 py-4 border-b ${isDark ? 'border-white/10' : 'border-elastic-dev-blue/10'}`}>
            <div className="flex items-center justify-between">
              <h3 className={`text-lg font-semibold ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                <FontAwesomeIcon icon={faFileContract} className="mr-2 opacity-70" />
                Contracts
              </h3>
              <span className={`text-sm ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                {loading ? 'Searching...' : `${results.total.toLocaleString()} results`}
              </span>
            </div>
          </div>
          <div className="max-h-[340px] overflow-y-auto">
            {loading && !results.hits.length ? (
              <div className="flex items-center justify-center py-16">
                <FontAwesomeIcon icon={faSpinner} spin className="text-2xl text-elastic-teal" />
              </div>
            ) : results.hits.length === 0 ? (
              <div className={`py-16 text-center ${isDark ? 'text-white/50' : 'text-elastic-dev-blue/50'}`}>
                No contracts found. Try adjusting your filters.
              </div>
            ) : (
              <table className="w-full text-sm">
                <thead className={`sticky top-0 ${isDark ? 'bg-white/10' : 'bg-elastic-blue/5'}`}>
                  <tr>
                    <th className={`text-left px-6 py-3 font-semibold ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>Vendor</th>
                    <th className={`text-left px-6 py-3 font-semibold ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>Agency</th>
                    <th className={`text-left px-6 py-3 font-semibold ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>Category</th>
                    <th className={`text-right px-6 py-3 font-semibold ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>Amount</th>
                    <th className={`text-left px-6 py-3 font-semibold ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>Status</th>
                  </tr>
                </thead>
                <tbody>
                  {results.hits.map((c, i) => (
                    <tr
                      key={c.contract_id || i}
                      className={`border-t ${isDark ? 'border-white/5 hover:bg-white/5' : 'border-elastic-dev-blue/5 hover:bg-elastic-blue/5'}`}
                    >
                      <td className="px-6 py-3">
                        <span className={`font-medium ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
                          {c.vendor_name?.slice(0, 30)}{(c.vendor_name?.length || 0) > 30 ? '…' : ''}
                        </span>
                      </td>
                      <td className={`px-6 py-3 ${isDark ? 'text-white/80' : 'text-elastic-dev-blue/80'}`}>
                        {c.agency?.slice(0, 25)}{(c.agency?.length || 0) > 25 ? '…' : ''}
                      </td>
                      <td className={`px-6 py-3 ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                        {c.contract_category}
                      </td>
                      <td className="px-6 py-3 text-right font-semibold text-elastic-teal">
                        {formatCurrency(c.contract_amount)}
                      </td>
                      <td className="px-6 py-3">
                        <span className={`px-2 py-0.5 rounded text-xs ${
                          c.status === 'active'
                            ? 'bg-green-500/20 text-green-600 dark:text-green-400'
                            : 'bg-gray-500/20 text-gray-600 dark:text-gray-400'
                        }`}>
                          {c.status}
                        </span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            )}
          </div>
        </motion.div>

        {/* Footer CTA */}
        <motion.div
          className="text-center mt-6"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.4 }}
        >
          <button
            onClick={onNext}
            className={`px-8 py-4 rounded-xl font-semibold text-lg transition-all ${
              isDark ? 'bg-elastic-teal text-elastic-dev-blue hover:bg-elastic-teal/90' : 'bg-elastic-blue text-white hover:bg-elastic-blue/90'
            }`}
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
          >
            Continue Presentation
            <FontAwesomeIcon icon={faArrowRight} className="ml-2" />
          </button>
        </motion.div>
      </div>
    </div>
  )
}

export default ProcurementSearchScene
