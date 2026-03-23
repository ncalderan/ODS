import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts'
import { parseMarkdownTables, tableToChartData } from '../utils/parseMarkdownTable'

function AgentResponseRenderer({ content, isDark, isAnalytics = false }) {
  if (!content || typeof content !== 'string') return <p className="text-sm whitespace-pre-wrap">{String(content)}</p>

  const { tables, textWithoutTables } = parseMarkdownTables(content)

  // For analytics agent: try to render tables as charts
  const chartData = isAnalytics && tables.length > 0 ? tableToChartData(tables[0]) : null

  return (
    <div className="space-y-3">
      {textWithoutTables && (
        <p className="text-sm whitespace-pre-wrap">{textWithoutTables}</p>
      )}
      {chartData && chartData.length > 0 && (
        <div className="mt-3 w-full h-48 min-w-[200px]">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={chartData} margin={{ top: 5, right: 10, left: 0, bottom: 5 }}>
              <CartesianGrid strokeDasharray="3 3" stroke={isDark ? 'rgba(255,255,255,0.1)' : 'rgba(0,0,0,0.1)'} />
              <XAxis
                dataKey="name"
                tick={{ fontSize: 11, fill: isDark ? 'rgba(255,255,255,0.8)' : 'rgba(0,0,0,0.7)' }}
                tickFormatter={(v) => (v?.length > 12 ? v.slice(0, 10) + '…' : v)}
              />
              <YAxis tick={{ fontSize: 10, fill: isDark ? 'rgba(255,255,255,0.8)' : 'rgba(0,0,0,0.7)' }} />
              <Tooltip
                contentStyle={{
                  backgroundColor: isDark ? '#1e3a5f' : '#fff',
                  border: isDark ? '1px solid rgba(255,255,255,0.2)' : '1px solid #e5e7eb',
                  borderRadius: '8px'
                }}
                labelStyle={{ color: isDark ? '#fff' : '#333' }}
                formatter={(value) => [value?.toLocaleString(), 'Value']}
              />
              <Bar
                dataKey="value"
                fill={isDark ? '#48EFCF' : '#0B64DD'}
                radius={[4, 4, 0, 0]}
              />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
      {tables.length > 0 && !chartData && (
        <div className="overflow-x-auto">
          <table className="text-xs border-collapse">
            <thead>
              <tr>
                {tables[0].headers.map((h, i) => (
                  <th key={i} className={`px-2 py-1 border ${isDark ? 'border-white/20' : 'border-gray-200'} text-left`}>
                    {h}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {tables[0].rows.map((row, ri) => (
                <tr key={ri}>
                  {row.map((cell, ci) => (
                    <td key={ci} className={`px-2 py-1 border ${isDark ? 'border-white/20' : 'border-gray-200'}`}>
                      {cell}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}

export default AgentResponseRenderer
