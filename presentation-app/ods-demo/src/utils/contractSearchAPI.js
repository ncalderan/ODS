/**
 * Contract search API - queries ods-contracts index via Elasticsearch
 */

// Use proxy in dev; in production build, /es would need to be proxied by your server
const ES_BASE = '/es'

function getAuthHeaders() {
  const apiKey = import.meta.env.VITE_ELASTIC_API_KEY
  if (apiKey) {
    return { Authorization: `ApiKey ${apiKey}` }
  }
  return {}
}

export async function searchContracts({ query = '', agency = '', vendor = '', category = '', minAmount, maxAmount, status = 'active', size = 20, from = 0 }) {
  const must = []

  if (query?.trim()) {
    must.push({
      multi_match: {
        query: query.trim(),
        fields: ['vendor_name.text', 'agency.text', 'description', 'contract_number'],
        type: 'best_fields',
        fuzziness: 'AUTO'
      }
    })
  }
  if (agency) must.push({ term: { agency } })
  if (vendor) must.push({ wildcard: { vendor_name: `*${vendor}*` } })
  if (category) must.push({ term: { contract_category: category } })
  if (status) must.push({ term: { status } })
  if (minAmount != null || maxAmount != null) {
    const range = {}
    if (minAmount != null) range.gte = minAmount
    if (maxAmount != null) range.lte = maxAmount
    must.push({ range: { contract_amount: range } })
  }

  const body = {
    size,
    from,
    query: must.length ? { bool: { must } } : { match_all: {} },
    sort: [{ contract_amount: 'desc' }],
    _source: ['contract_id', 'contract_number', 'vendor_name', 'agency', 'description', 'contract_amount', 'expenditures_to_date', 'start_date', 'end_date', 'contract_category', 'method_of_award', 'status']
  }

  const url = `${ES_BASE}/ods-contracts/_search`
  let res
  try {
    res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', ...getAuthHeaders() },
      body: JSON.stringify(body)
    })
  } catch (e) {
    throw new Error(`Failed to fetch: ${e.message}. Ensure npm run dev is running and VITE_ELASTIC_API_KEY is set in .env`)
  }
  if (!res.ok) {
    const errBody = await res.text()
    let errMsg = `Search failed: ${res.status}`
    try {
      const errJson = JSON.parse(errBody)
      const reason = errJson?.error?.reason || errJson?.error?.root_cause?.[0]?.reason
      if (reason) errMsg += ` - ${reason}`
    } catch (_) {}
    throw new Error(errMsg)
  }
  const json = await res.json()
  return {
    hits: json.hits?.hits?.map(h => ({ ...h._source, _id: h._id })) || [],
    total: json.hits?.total?.value ?? json.hits?.total ?? 0
  }
}

export async function getContractFacets() {
  const body = {
    size: 0,
    aggs: {
      agencies: { terms: { field: 'agency', size: 50, order: { _key: 'asc' } } },
      categories: { terms: { field: 'contract_category', size: 20 } }
    }
  }
  const url = `${ES_BASE}/ods-contracts/_search`
  let res
  try {
    res = await fetch(url, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', ...getAuthHeaders() },
      body: JSON.stringify(body)
    })
  } catch (e) {
    throw new Error(`Failed to fetch: ${e.message}. Ensure npm run dev is running and VITE_ELASTIC_API_KEY is set in .env`)
  }
  if (!res.ok) {
    const errBody = await res.text()
    let errMsg = `Facets failed: ${res.status}`
    try {
      const errJson = JSON.parse(errBody)
      const reason = errJson?.error?.reason || errJson?.error?.root_cause?.[0]?.reason
      if (reason) errMsg += ` - ${reason}`
    } catch (_) {}
    throw new Error(errMsg)
  }
  const json = await res.json()
  const aggs = json.aggregations || {}
  return {
    agencies: (aggs.agencies?.buckets || []).map(b => b.key),
    categories: (aggs.categories?.buckets || []).map(b => b.key)
  }
}
