import { defineConfig, loadEnv } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig(({ mode }) => {
  // Load env vars
  const env = loadEnv(mode, process.cwd(), '')
  
  return {
    plugins: [react()],
    base: './',
    preview: {
      proxy: {
        '/es': {
          target: env.VITE_ELASTIC_ENDPOINT || env.VITE_KIBANA_URL?.replace('.kb.', '.es.').replace(':9243', ':443') || 'https://nick-test-ramp.es.us-east-2.aws.elastic-cloud.com:443',
          changeOrigin: true,
          secure: false,
          rewrite: (path) => path.replace(/^\/es/, ''),
          configure: (proxy) => {
            proxy.on('proxyReq', (proxyReq) => {
              const apiKey = env.VITE_ELASTIC_API_KEY
              if (apiKey) proxyReq.setHeader('Authorization', `ApiKey ${apiKey}`)
              proxyReq.setHeader('Content-Type', 'application/json')
            })
          }
        }
      }
    },
    server: {
      proxy: {
        // Elasticsearch API for contract search (must be before /api)
        '/es': {
          target: env.VITE_ELASTIC_ENDPOINT || env.VITE_KIBANA_URL?.replace('.kb.', '.es.').replace(':9243', ':443') || 'https://nick-test-ramp.es.us-east-2.aws.elastic-cloud.com:443',
          changeOrigin: true,
          secure: false,
          rewrite: (path) => path.replace(/^\/es/, ''),
          configure: (proxy) => {
            proxy.on('proxyReq', (proxyReq, req) => {
              const apiKey = env.VITE_ELASTIC_API_KEY
              if (apiKey) proxyReq.setHeader('Authorization', `ApiKey ${apiKey}`)
              proxyReq.setHeader('Content-Type', 'application/json')
              console.log('[ES Proxy]', req.method, req.url, '→', env.VITE_ELASTIC_ENDPOINT || 'derived')
            })
            proxy.on('proxyRes', (proxyRes, req) => {
              if (proxyRes.statusCode >= 400) {
                console.log('[ES Proxy]', proxyRes.statusCode, 'for', req.url)
              }
            })
          }
        },
        '/api': {
          target: env.VITE_KIBANA_URL || 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com:9243',
          changeOrigin: true,
          secure: true,
          cookieDomainRewrite: '', // Forward cookies from browser
          configure: (proxy, _options) => {
            proxy.on('proxyReq', (proxyReq, req, _res) => {
              // Debug: Log what we're doing
              const hasCookies = !!req.headers.cookie
              const targetUrl = env.VITE_KIBANA_URL || 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com:9243'
              console.log(`[Proxy] ${req.method} ${req.url} → ${targetUrl}${req.url}`)
              console.log(`[Proxy] Has cookies: ${hasCookies}`)
              if (hasCookies) {
                console.log(`[Proxy] Cookies: ${req.headers.cookie.substring(0, 100)}...`)
              }
              
              // Check for manually provided session cookie in X-Session-Cookie header
              // (Browsers won't send cookies from Kibana domain to localhost)
              const manualSessionCookie = req.headers['x-session-cookie']
              if (manualSessionCookie) {
                // Use ONLY the manually provided session cookie
                // Don't mix with browser cookies - they might be expired or wrong
                proxyReq.setHeader('Cookie', `sid=${manualSessionCookie}`)
                console.log(`[Proxy] ✅ Using manually provided session cookie`)
                console.log(`[Proxy] Cookie length: ${manualSessionCookie.length} chars`)
                console.log(`[Proxy] Cookie preview: ${manualSessionCookie.substring(0, 50)}...`)
              } else if (req.headers.cookie) {
                // Check if browser cookie has sid
                const hasSid = req.headers.cookie.includes('sid=')
                if (hasSid) {
                  // Extract just the sid cookie from browser cookies
                  const cookieMatch = req.headers.cookie.match(/sid=([^;]+)/)
                  if (cookieMatch) {
                    proxyReq.setHeader('Cookie', `sid=${cookieMatch[1]}`)
                    console.log(`[Proxy] Using sid cookie from browser`)
                  } else {
                    proxyReq.setHeader('Cookie', req.headers.cookie)
                    console.log(`[Proxy] Forwarding all cookies to Kibana`)
                  }
                } else {
                  // No sid cookie, forward as-is
                  proxyReq.setHeader('Cookie', req.headers.cookie)
                  console.log(`[Proxy] Forwarding cookies (no sid found)`)
                }
              }
              
              // Try basic auth if credentials are provided (for workflow endpoints)
              const kibanaUser = env.VITE_KIBANA_USERNAME || 'logen'
              const kibanaPassword = env.VITE_KIBANA_PASSWORD || 'changeme'
              
              // For workflow endpoints, try basic auth if no cookies
              if (req.url.includes('/workflows/') && !req.headers.cookie && !manualSessionCookie && kibanaUser && kibanaPassword) {
                const basicAuth = Buffer.from(`${kibanaUser}:${kibanaPassword}`).toString('base64')
                proxyReq.setHeader('Authorization', `Basic ${basicAuth}`)
                console.log(`[Proxy] Using Basic Auth for workflow endpoint`)
              } else {
                // Add API key as fallback (for other endpoints that support it)
                const apiKey = env.VITE_ELASTIC_API_KEY || 'Vm9sbmtKd0IyTGZjUzBBaFJFWlQ6aU0tRXhoYUU2ZllNcEc5d3BUVDNkUQ=='
                if (apiKey && !req.headers.cookie) {
                  // Only use API key if no cookies (session) available
                  proxyReq.setHeader('Authorization', `ApiKey ${apiKey}`)
                  console.log(`[Proxy] Using API Key`)
                }
              }
              
              proxyReq.setHeader('kbn-xsrf', 'true')
            })
            
            proxy.on('proxyRes', (proxyRes, req, res) => {
              // Debug: Log response
              console.log(`[Proxy] Response: ${proxyRes.statusCode} for ${req.url}`)
              if (proxyRes.statusCode === 401) {
                console.log(`[Proxy] ⚠️  401 Unauthorized - Check if cookies are being forwarded`)
              }
            })
          }
        }
      }
    }
  }
})
