# CORS Fix for Chatbot API

## Problem

"Failed to fetch" error when calling Kibana API from browser due to CORS restrictions.

## Solution

Two approaches:

### Option 1: Vite Proxy (Development - Recommended)

**Already configured in `vite.config.js`**

The Vite dev server proxies API calls, avoiding CORS issues:

```javascript
// vite.config.js
server: {
  proxy: {
    '/api': {
      target: 'https://your-kibana-url',
      changeOrigin: true,
      // Automatically adds API key header
    }
  }
}
```

**How it works:**
- Browser calls: `http://localhost:5173/api/agent_builder/converse`
- Vite proxies to: `https://your-kibana-url/api/agent_builder/converse`
- No CORS issues!

**Usage:**
```bash
npm run dev  # Proxy is automatic
```

### Option 2: Direct API Call (Production)

For production builds, you need to:

1. **Enable CORS in Kibana** (if you have access):
   - Add your domain to Kibana CORS settings
   - Or use a reverse proxy

2. **Use environment variables:**
   ```env
   VITE_KIBANA_URL=https://your-kibana-url
   VITE_ELASTIC_API_KEY=your-key
   ```

## Current Configuration

✅ **Vite proxy configured** - Works in development
✅ **Direct API fallback** - For production (requires CORS)

## Testing

### Development (with proxy):
```bash
npm run dev
# Chatbots should work - proxy handles CORS
```

### Production:
```bash
npm run build
npm run preview
# Requires CORS enabled in Kibana
```

## Troubleshooting

### Still getting CORS errors?

1. **Check Vite proxy is working:**
   - Look for proxy logs in terminal
   - Check browser Network tab - requests should go to `localhost:5173/api`

2. **Verify environment variables:**
   ```bash
   cat presentation-app/ods-demo/.env
   ```

3. **Check Kibana URL:**
   - Should be Kibana URL (`.kb.`), not Elasticsearch (`.es.`)
   - Format: `https://cluster.kb.region.aws.elastic-cloud.com`

4. **Test API directly:**
   ```bash
   curl -X POST "https://your-kibana-url/api/agent_builder/converse" \
     -H "Authorization: ApiKey your-key" \
     -H "kbn-xsrf: true" \
     -H "Content-Type: application/json" \
     -d '{"input": "test", "agent_id": "ods-analytics-assistant"}'
   ```

## Alternative: Backend Proxy

If CORS can't be enabled, create a backend proxy:

```javascript
// Express.js example
app.post('/api/agent_builder/converse', async (req, res) => {
  const response = await fetch(`${KIBANA_URL}/api/agent_builder/converse`, {
    method: 'POST',
    headers: {
      'Authorization': `ApiKey ${API_KEY}`,
      'Content-Type': 'application/json',
      'kbn-xsrf': 'true'
    },
    body: JSON.stringify(req.body)
  })
  const data = await response.json()
  res.json(data)
})
```

But Vite proxy should work for development!
