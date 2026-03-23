/**
 * Parse markdown tables from agent response text.
 * Returns { tables: [...], textWithoutTables: string }
 */

export function parseMarkdownTables(text) {
  if (!text || typeof text !== 'string') return { tables: [], textWithoutTables: text || '' }

  const lines = text.split('\n')
  const tables = []
  let currentTable = null
  let textParts = []
  let inTable = false

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i]
    const trimmed = line.trim()

    // Match table row: | col1 | col2 | col3 |
    const rowMatch = trimmed.match(/^\|(.+)\|$/)
    if (rowMatch) {
      const cells = rowMatch[1].split('|').map(c => c.trim())
      // Skip separator row (|---|---|)
      if (cells.every(c => /^[-:]+$/.test(c))) {
        inTable = true
        continue
      }
      if (!currentTable) {
        currentTable = { headers: cells, rows: [] }
        inTable = true
      } else {
        currentTable.rows.push(cells)
      }
      continue
    }

    // Non-table line - flush current table
    if (currentTable && currentTable.rows.length > 0) {
      tables.push(currentTable)
      currentTable = null
    }
    inTable = false
    textParts.push(line)
  }

  if (currentTable && currentTable.rows.length > 0) {
    tables.push(currentTable)
  }

  const textWithoutTables = textParts.join('\n').trim()
  return { tables, textWithoutTables }
}

/**
 * Convert parsed table to chart-friendly format.
 * Assumes first column = label, second column = value (numeric).
 */
export function tableToChartData(table) {
  if (!table || !table.headers || !table.rows.length) return null
  const headers = table.headers
  const labelCol = headers[0]?.toLowerCase() || 'name'
  const valueCol = headers[1]?.toLowerCase() || 'value'

  return table.rows.map(row => {
    const label = String(row[0] || '').trim()
    let value = row[1]
    if (typeof value === 'string') {
      value = parseFloat(String(value).replace(/[,$%]/g, '')) || 0
    }
    return { name: label || 'Unknown', value: Number(value) || 0 }
  }).filter(d => d.name && !isNaN(d.value))
}
