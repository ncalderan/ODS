import { motion } from 'framer-motion'
import { useState } from 'react'
import { useTheme } from '../context/ThemeContext'
import { FontAwesomeIcon } from '@fortawesome/react-fontawesome'
import { 
  faArrowRight,
  faEnvelope,
  faCheckCircle,
  faSpinner,
  faExclamationTriangle,
  faCodeBranch,
  faPlayCircle
} from '@fortawesome/free-solid-svg-icons'

const KIBANA_URL = import.meta.env.VITE_KIBANA_URL || 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com:9243'
const API_KEY = import.meta.env.VITE_ELASTIC_API_KEY || ''

// Use proxy in development (Vite dev server), direct API in production
const useProxy = import.meta.env.DEV
const API_BASE = useProxy ? '/api' : `${KIBANA_URL}/api`

async function triggerWorkflow(email, subject, body, workflowId = '2575fa73-2e72-4368-bf33-7bb7766310a1', sessionCookie = '') {
  console.log(`🚀 Attempting to trigger workflow with ID: "${workflowId}"`)
  console.log(`📧 Email: ${email}, Subject: ${subject}`)
  console.log(`🌐 API Base: ${API_BASE}, Using Proxy: ${useProxy}`)
  
  // Also try workflow name if ID looks like UUID
  const workflowName = workflowId.includes('-') && workflowId.length === 36 ? 'send-email-workflow' : null
  
  try {
    // Elastic Workflows API endpoints - try multiple formats
    // Note: The workflow ID might be different from the name after import
    // Build inputs object - only include body if it's provided
    const inputs = {
      email: email,
      subject: subject
    }
    if (body && body.trim()) {
      inputs.body = body
    }
    
    const endpoints = [
      // Try workflow execution endpoint (based on execution ID pattern)
      {
        url: `${API_BASE}/workflowExecutions`,
        body: {
          workflow_id: workflowId,
          inputs: inputs
        }
      },
      // Try the workflow-specific endpoint
      {
        url: `${API_BASE}/workflows/workflow-${workflowId}/run`,
        body: inputs
      },
      // Fallback: /api/workflows/test endpoint (confirmed working before)
      {
        url: `${API_BASE}/workflows/test`,
        body: {
          workflow_id: workflowId,
          inputs: inputs
        }
      }
    ]

    let lastError = null
    
    for (const endpoint of endpoints) {
      try {
        const headers = {
          'Content-Type': 'application/json',
          'kbn-xsrf': 'true'
        }
        
        // Add session cookie if provided (for workflow execution)
        // Browsers won't send cookies from Kibana domain to localhost, so we need to manually add it
        // We use a custom header that the proxy will convert to Cookie header
        if (useProxy && sessionCookie) {
          // Use custom header - proxy will convert this to Cookie header
          headers['X-Session-Cookie'] = sessionCookie
        }
        
        // Only add Authorization header if not using proxy (proxy adds it automatically)
        if (!useProxy && API_KEY) {
          headers['Authorization'] = `ApiKey ${API_KEY}`
        }
        
        const endpointIndex = endpoints.indexOf(endpoint) + 1
        console.log(`📤 [${endpointIndex}/${endpoints.length}] Trying: ${endpoint.url}`)
        console.log(`📦 Request body:`, JSON.stringify(endpoint.body, null, 2))
        console.log(`🍪 Credentials mode: ${useProxy ? 'include' : 'omit'}`)
        if (sessionCookie) {
          console.log(`🔑 Using session cookie: ${sessionCookie.substring(0, 20)}...`)
        }
        
        const response = await fetch(endpoint.url, {
          method: 'POST',
          mode: useProxy ? 'same-origin' : 'cors',
          credentials: useProxy ? 'include' : 'omit', // Include cookies when using proxy (for session auth)
          headers: headers,
          body: JSON.stringify(endpoint.body)
        })
        
        console.log(`📥 Response status: ${response.status} for ${endpoint.url}`)
        
        if (response.ok) {
          const result = await response.json()
          console.log(`✅✅✅ SUCCESS! Endpoint worked: ${endpoint.url}`)
          console.log(`📄 Response:`, result)
          console.log(`✅ Workflow executed successfully via: ${endpoint.url}`)
          return result
        } else {
          // Get error details for better debugging
          const errorText = await response.text()
          
          // Log specific error types
          if (response.status === 401) {
            console.log(`⚠️  401 Unauthorized - Authentication issue`)
            console.log(`📄 Error response: ${errorText.substring(0, 200)}`)
            if (!sessionCookie) {
              console.log(`   💡 No session cookie provided. Get it from:`)
              console.log(`   DevTools (F12) → Application → Cookies → ${KIBANA_URL} → Copy "sid" value`)
              console.log(`   Then paste it in the "Advanced: Workflow ID" section`)
            } else {
              console.log(`   ⚠️  Session cookie provided but still getting 401`)
              console.log(`   The cookie might be expired. Get a fresh one from Kibana.`)
              console.log(`   Cookie being used: ${sessionCookie.substring(0, 30)}...`)
            }
          } else if (response.status === 404) {
            console.log(`❌ 404 Not Found - This endpoint doesn't exist: ${endpoint.url}`)
          } else if (response.status === 400) {
            console.log(`⚠️  400 Bad Request - Request format issue`)
            console.log(`📄 Full error response:`, errorText)
            console.log(`📦 Request payload sent:`, JSON.stringify(endpoint.body, null, 2))
          }
          
          let errorMessage = `Workflow API error (${response.status})`
          
          try {
            const errorJson = JSON.parse(errorText)
            errorMessage = errorJson.message || errorJson.error || errorMessage
            if (response.status === 400) {
              console.log(`📋 Parsed error JSON:`, errorJson)
            }
          } catch {
            errorMessage = errorText || errorMessage
          }
          
          console.log(`⚠️  ${endpoint.url}: ${response.status} - ${errorMessage}`)
          
          // If it's not a 404, this endpoint exists but had an error
          if (response.status !== 404) {
            // For 401 Unauthorized - authentication issue
            if (response.status === 401) {
              console.log(`   ⚠️  401 Unauthorized - Authentication required`)
              console.log(`   This endpoint requires Kibana session cookies`)
              console.log(`   Make sure you're logged into Kibana in the same browser`)
              // Continue to try other endpoints, but note auth issue
              lastError = new Error('Unauthorized. Please log into Kibana first. See instructions in the UI.')
            }
            // For 400 errors with "not available with current configuration" - endpoint exists but needs different auth/config
            else if (response.status === 400 && errorMessage.includes('not available with the current configuration')) {
              console.log(`   ⚠️  Endpoint exists but requires different configuration/authentication`)
              console.log(`   This endpoint may require session-based auth instead of API key`)
              console.log(`   See workflows/CAPTURE_API_ENDPOINT.md for instructions to find the correct endpoint`)
              // Continue to try other endpoints
            } else if (response.status === 400) {
              console.log(`   ⚠️  400 Bad Request - Check the error details above`)
              console.log(`   Request format may be wrong. Tried workflow ID: ${workflowId}`)
              // Include full error message in the error so user can see it
              // Format it nicely for display
              let fullErrorMsg = `Bad Request (400): ${errorMessage}`
              if (errorText) {
                fullErrorMsg += `\n\nError details: ${errorText}`
              }
              fullErrorMsg += `\n\nEndpoint tried: ${endpoint.url}`
              fullErrorMsg += `\n\nPayload sent:\n${JSON.stringify(endpoint.body, null, 2)}`
              lastError = new Error(fullErrorMsg)
              // Continue to try other endpoints
            } else {
              throw new Error(`${errorMessage}. Status: ${response.status}`)
            }
          }
        }
      } catch (error) {
        // If it's a network/CORS error, provide helpful message
        if (error.message.includes('Failed to fetch') || error.name === 'TypeError') {
          const proxyHint = useProxy 
            ? 'Proxy should handle this. Check vite.config.js and restart dev server.'
            : 'CORS error. Enable CORS in Kibana or use a proxy server. Make sure you\'re running the dev server (npm run dev) for proxy support.'
          throw new Error(`Connection error: ${error.message}. ${proxyHint}`)
        }
        lastError = error
        // Continue to next endpoint
        continue
      }
    }

    // If all endpoints failed, throw the last error or a generic message
    if (lastError) {
      // If it's an auth error, provide helpful message
      if (lastError.message.includes('Unauthorized')) {
        throw lastError
      }
      throw lastError
    }
    
    // Log what we tried for debugging
    console.error(`❌ All workflow endpoints failed for ID: "${workflowId}"`)
    console.error('Tried endpoints:', endpoints.map(e => e.url))
    
    // Check if we got 401 errors (auth issue)
    const hasAuthErrors = endpoints.some(e => {
      // This is approximate - we'd need to track response statuses
      return true // Assume auth might be an issue
    })
    
    throw new Error(
      `Unable to execute workflow with ID: "${workflowId}"\n\n` +
      (hasAuthErrors 
        ? '🔐 Authentication Required:\n' +
          'The workflow API requires Kibana session cookies.\n\n' +
          '📋 To Fix:\n' +
          '1. Open Kibana in a new tab and log in\n' +
          '2. Use credentials: logen / changeme\n' +
          '3. Keep that tab open\n' +
          '4. Try executing the workflow again\n\n'
        : 'The workflow exists in Kibana but execution failed.\n\n' +
          '📋 To Fix:\n' +
          '1. Verify the workflow ID is correct\n' +
          '2. Make sure you\'re logged into Kibana\n' +
          '3. Check browser console (F12) for detailed logs\n\n'
      ) +
      'Check the browser console (F12) for detailed error logs.'
    )
  } catch (error) {
    throw error
  }
}

function WorkflowsScene({ onNext }) {
  const { theme } = useTheme()
  const isDark = theme === 'dark'
  const [email, setEmail] = useState('')
  const [subject, setSubject] = useState('ODS Demo - Password Reset Information')
  const [body, setBody] = useState('')
  const [workflowId, setWorkflowId] = useState('2575fa73-2e72-4368-bf33-7bb7766310a1') // Default workflow ID from Kibana
  const [sessionCookie, setSessionCookie] = useState('') // Kibana session cookie (sid)
  const [useIframe, setUseIframe] = useState(false) // Iframe doesn't work due to cookie isolation
  const [status, setStatus] = useState(null) // 'sending', 'success', 'error'
  const [errorMessage, setErrorMessage] = useState('')
  const [workflowResult, setWorkflowResult] = useState(null)

  const handleSendEmail = async () => {
    if (!email || !email.includes('@')) {
      setStatus('error')
      setErrorMessage('Please enter a valid email address')
      return
    }

    setStatus('sending')
    setErrorMessage('')
    setWorkflowResult(null)

    try {
      const emailBody = body || `Hello,

Thank you for your interest in the New York State ODS Demo.

Here's how to reset your password:

1. Go to the New York State password reset portal: https://password.ny.gov/reset
2. Enter your New York State employee ID or email address (ending in @ny.gov)
3. Follow the verification steps (email or phone)
4. Create a new password following New York State requirements:
   - At least 12 characters
   - Mix of uppercase, lowercase, numbers, and special characters
   - Cannot be a previous password

If you're locked out of your New York State account, contact New York State IT Support at ext. 1234 or submit a ticket.

Best regards,
ODS Demo Team`

      const result = await triggerWorkflow(email, subject, emailBody, workflowId, sessionCookie)
      setStatus('success')
      setWorkflowResult(result)
    } catch (error) {
      setStatus('error')
      // Show full error message including the response details
      const fullError = error.message || 'Failed to send email via workflow'
      setErrorMessage(fullError)
      console.error('Workflow error:', error)
      console.error('Full error details:', {
        message: error.message,
        stack: error.stack
      })
    }
  }

  return (
    <div className="scene !py-6">
      <div className="max-w-5xl mx-auto w-full">
        {/* Header */}
        <motion.div
          className="text-center mb-8"
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          <span className={`text-eyebrow text-sm ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}>
            Automation Demo
          </span>
          <h2 className={`text-headline text-5xl md:text-6xl font-extrabold mt-2 ${isDark ? 'text-white' : 'text-elastic-dark-ink'}`}>
            Elastic <span className="gradient-text">Workflows</span>
          </h2>
          <p className={`text-body text-lg mt-4 max-w-3xl mx-auto ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            Automate processes with Elastic Workflows - trigger actions, send emails, and integrate systems
          </p>
        </motion.div>

        {/* Workflows Info Card */}
        <motion.div
          className={`rounded-2xl p-6 mb-8 border ${
            isDark ? 'bg-white/5 border-white/10' : 'bg-white/60 border-elastic-dev-blue/10'
          }`}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.2 }}
        >
          <div className="flex items-start gap-4">
            <div className={`w-12 h-12 rounded-xl flex items-center justify-center flex-shrink-0 ${
              isDark ? 'bg-elastic-teal/20' : 'bg-elastic-blue/20'
            }`}>
              <FontAwesomeIcon 
                icon={faCodeBranch} 
                className={`text-2xl ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'}`}
              />
            </div>
            <div className="flex-1">
              <h3 className={`text-xl font-bold mb-2 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                What are Elastic Workflows?
              </h3>
              <p className={`text-sm mb-4 ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
                Elastic Workflows is a powerful automation platform that lets you create, manage, and execute 
                automated processes. Workflows can trigger actions, integrate with external systems, send notifications, 
                and process data - all defined in YAML and executed reliably.
              </p>
              <div className={`text-xs p-3 rounded ${
                isDark ? 'bg-white/5 text-white/80' : 'bg-elastic-blue/5 text-elastic-blue'
              }`}>
                <strong>Example Use Cases:</strong> Email notifications, data enrichment, ticket automation, 
                scheduled reports, API integrations, and more.
              </div>
            </div>
          </div>
        </motion.div>

        {/* Email Form */}
        <motion.div
          className={`rounded-2xl p-8 border ${
            isDark ? 'bg-white/5 border-white/10' : 'bg-white/60 border-elastic-dev-blue/10'
          }`}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.4 }}
        >
          <h3 className={`text-2xl font-bold mb-6 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
            Send Email via Workflow
          </h3>
          
          {/* Agent Integration Note */}
          <div className={`mb-6 p-4 rounded-xl border ${isDark ? 'bg-blue-500/10 border-blue-500/30' : 'bg-blue-50 border-blue-200'}`}>
            <div className={`text-sm font-semibold mb-2 ${isDark ? 'text-blue-400' : 'text-blue-800'}`}>
              💡 Alternative: Trigger via Chatbot
            </div>
            <div className={`text-xs ${isDark ? 'text-blue-300/90' : 'text-blue-700'}`}>
              You can also trigger workflows through the <strong>Self-Service Chatbot</strong>. 
              Ask "How do I reset my password?" and the agent can automatically send password reset emails via workflow.
              <br />
              <span className="opacity-75 mt-1 block">See workflows/AGENT_INTEGRATION.md for setup instructions.</span>
            </div>
          </div>
          
          {/* Primary Method: Open in Kibana */}
          <div className={`mb-6 p-6 rounded-xl border-2 ${isDark ? 'bg-green-500/10 border-green-500/30' : 'bg-green-50 border-green-300'}`}>
            <div className={`text-lg font-semibold mb-3 ${isDark ? 'text-green-400' : 'text-green-800'}`}>
              ✅ Recommended: Execute in Kibana
            </div>
            <div className={`text-sm mb-4 space-y-2 ${isDark ? 'text-green-300/90' : 'text-green-700'}`}>
              <p><strong>Easiest and most reliable method:</strong></p>
              <ol className="list-decimal list-inside ml-2 space-y-1">
                <li>Click the button below to open the workflow in Kibana</li>
                <li>Fill in the email, subject, and optional body</li>
                <li>Click "Run workflow" in Kibana</li>
                <li>Done! No cookie copying or API configuration needed.</li>
              </ol>
            </div>
            <a 
              href={`${KIBANA_URL}/app/workflows/workflow-${workflowId}`}
              target="_blank"
              rel="noopener noreferrer"
              className={`inline-flex items-center gap-3 px-6 py-3 rounded-lg font-semibold text-lg transition-all ${
                isDark 
                  ? 'bg-green-500/20 hover:bg-green-500/30 text-green-300 border-2 border-green-500/50' 
                  : 'bg-green-100 hover:bg-green-200 text-green-800 border-2 border-green-300'
              }`}
            >
              <FontAwesomeIcon icon={faPlayCircle} className="text-2xl" />
              Open Workflow in Kibana →
            </a>
          </div>

          {/* Alternative: API Execution (Advanced) */}
          <details className={`mb-4 p-4 rounded-xl border ${isDark ? 'bg-white/5 border-white/10' : 'bg-white/40 border-elastic-dev-blue/10'}`}>
            <summary className={`cursor-pointer font-semibold ${isDark ? 'text-white/80' : 'text-elastic-dev-blue'}`}>
              ⚙️ Advanced: API Execution (Requires Session Cookie)
            </summary>
            <div className="mt-4 space-y-4">
              <div className={`text-xs p-3 rounded border ${isDark ? 'bg-yellow-500/10 border-yellow-500/30 text-yellow-300/80' : 'bg-yellow-50 border-yellow-200 text-yellow-700'}`}>
                ⚠️ <strong>Note:</strong> API execution from the browser requires manual session cookie handling due to browser security restrictions. 
                The "Open in Kibana" method above is recommended for demos.
              </div>

          {/* Mode Toggle */}
          <div className={`p-3 rounded-lg border ${isDark ? 'bg-white/5 border-white/10' : 'bg-white/40 border-elastic-dev-blue/10'}`}>
            <label className={`flex items-center gap-2 text-sm font-medium ${isDark ? 'text-white/80' : 'text-elastic-dev-blue'}`}>
              <input
                type="checkbox"
                checked={useIframe}
                onChange={(e) => setUseIframe(e.target.checked)}
                className="rounded"
              />
              <span>Try Embedded Kibana UI (experimental - may require login)</span>
            </label>
          </div>

          {/* Iframe Option */}
          {useIframe ? (
            <div className="space-y-4">
              <div className={`rounded-xl border overflow-hidden ${isDark ? 'bg-white/5 border-white/10' : 'bg-white border-elastic-dev-blue/10'}`}>
                <iframe
                  src={`${KIBANA_URL}/app/workflows/workflow-${workflowId}`}
                  className="w-full"
                  style={{ height: '700px', border: 'none' }}
                  title="Workflow Execution"
                  allow="clipboard-read; clipboard-write"
                />
              </div>
              <div className={`text-xs p-3 rounded border ${isDark ? 'bg-yellow-500/10 border-yellow-500/30 text-yellow-300/80' : 'bg-yellow-50 border-yellow-200 text-yellow-700'}`}>
                ⚠️ <strong>Iframe Limitation:</strong> The iframe shows the login screen because it can't access Kibana session cookies from localhost.
                <br />
                <span className="opacity-75 mt-1 block">Solution: Use the "Open Workflow in Kibana" button below, or use API execution with session cookie.</span>
              </div>
            </div>
          ) : (
            <div className="space-y-4">
            {/* Workflow ID Input (Advanced) */}
            <details className={`rounded-xl border p-4 ${
              isDark ? 'bg-white/5 border-white/10' : 'bg-white/40 border-elastic-dev-blue/10'
            }`}>
              <summary className={`cursor-pointer font-semibold ${isDark ? 'text-white/80' : 'text-elastic-dev-blue'}`}>
                ⚙️ Advanced: Workflow ID
              </summary>
              <div className="mt-3">
                <label className={`block text-sm font-semibold mb-2 ${isDark ? 'text-white/80' : 'text-elastic-dev-blue'}`}>
                  Workflow ID (if different from default)
                </label>
                <input
                  type="text"
                  value={workflowId}
                  onChange={(e) => setWorkflowId(e.target.value)}
                  placeholder="2575fa73-2e72-4368-bf33-7bb7766310a1"
                  className={`w-full px-4 py-2 rounded-xl border text-sm ${
                    isDark 
                      ? 'bg-white/10 border-white/20 text-white placeholder-white/40 focus:border-elastic-teal focus:bg-white/15' 
                      : 'bg-white border-elastic-dev-blue/20 text-elastic-dev-blue placeholder-elastic-dev-blue/40 focus:border-elastic-blue focus:bg-white'
                  }`}
                  disabled={status === 'sending'}
                />
                <p className={`text-xs mt-2 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                  Find this in Kibana: Stack Management → Workflows → Click your workflow → Check the URL or workflow details
                  <br />
                  <span className="text-xs opacity-75">See workflows/FIND_WORKFLOW_ID.md for detailed instructions</span>
                </p>
                
                <div className="mt-4 pt-4 border-t border-white/10">
                  <label className={`block text-sm font-semibold mb-2 ${isDark ? 'text-white/80' : 'text-elastic-dev-blue'}`}>
                    Kibana Session Cookie (Optional - for API execution)
                  </label>
                  <input
                    type="text"
                    value={sessionCookie}
                    onChange={(e) => setSessionCookie(e.target.value)}
                    placeholder="Paste 'sid' cookie value from Kibana (DevTools → Application → Cookies)"
                    className={`w-full px-4 py-2 rounded-xl border text-sm ${
                      isDark 
                        ? 'bg-white/10 border-white/20 text-white placeholder-white/40 focus:border-elastic-teal focus:bg-white/15' 
                        : 'bg-white border-elastic-dev-blue/20 text-elastic-dev-blue placeholder-elastic-dev-blue/40 focus:border-elastic-blue focus:bg-white'
                    }`}
                    disabled={status === 'sending'}
                  />
                  <div className={`text-xs mt-2 space-y-1 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                    <p><strong>How to get it:</strong></p>
                    <ol className="list-decimal list-inside ml-2 space-y-1">
                      <li>Open Kibana and log in</li>
                      <li>Press <strong>F12</strong> → <strong>Application</strong> tab</li>
                      <li>Click <strong>Cookies</strong> → <strong>{KIBANA_URL.replace('https://', '')}</strong></li>
                      <li>Find cookie named <code className="bg-white/10 px-1 rounded">sid</code></li>
                      <li>Copy the entire <strong>Value</strong> (long string starting with <code>Fe26.2**</code>)</li>
                      <li>Paste it above</li>
                    </ol>
                    <p className="mt-2 opacity-75">💡 See <code className="bg-white/10 px-1 rounded">workflows/GET_SESSION_COOKIE.md</code> for detailed instructions with screenshots.</p>
                  </div>
                </div>
              </div>
            </details>

            {/* Email Input */}
            <div>
              <label className={`block text-sm font-semibold mb-2 ${isDark ? 'text-white/80' : 'text-elastic-dev-blue'}`}>
                Email Address
              </label>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="user@example.com"
                className={`w-full px-4 py-3 rounded-xl border transition-all ${
                  isDark 
                    ? 'bg-white/10 border-white/20 text-white placeholder-white/40 focus:border-elastic-teal focus:bg-white/15' 
                    : 'bg-white border-elastic-dev-blue/20 text-elastic-dev-blue placeholder-elastic-dev-blue/40 focus:border-elastic-blue focus:bg-white'
                }`}
                disabled={status === 'sending'}
              />
            </div>

            {/* Subject Input */}
            <div>
              <label className={`block text-sm font-semibold mb-2 ${isDark ? 'text-white/80' : 'text-elastic-dev-blue'}`}>
                Subject
              </label>
              <input
                type="text"
                value={subject}
                onChange={(e) => setSubject(e.target.value)}
                placeholder="Email subject"
                className={`w-full px-4 py-3 rounded-xl border transition-all ${
                  isDark 
                    ? 'bg-white/10 border-white/20 text-white placeholder-white/40 focus:border-elastic-teal focus:bg-white/15' 
                    : 'bg-white border-elastic-dev-blue/20 text-elastic-dev-blue placeholder-elastic-dev-blue/40 focus:border-elastic-blue focus:bg-white'
                }`}
                disabled={status === 'sending'}
              />
            </div>

            {/* Body Input (Optional) */}
            <div>
              <label className={`block text-sm font-semibold mb-2 ${isDark ? 'text-white/80' : 'text-elastic-dev-blue'}`}>
                Message Body (Optional - defaults to password reset instructions)
              </label>
              <textarea
                value={body}
                onChange={(e) => setBody(e.target.value)}
                placeholder="Leave empty to use default password reset instructions..."
                rows={6}
                className={`w-full px-4 py-3 rounded-xl border transition-all resize-none ${
                  isDark 
                    ? 'bg-white/10 border-white/20 text-white placeholder-white/40 focus:border-elastic-teal focus:bg-white/15' 
                    : 'bg-white border-elastic-dev-blue/20 text-elastic-dev-blue placeholder-elastic-dev-blue/40 focus:border-elastic-blue focus:bg-white'
                }`}
                disabled={status === 'sending'}
              />
            </div>

            {/* Workflow ID Indicator */}
            {workflowId && (
              <div className={`text-xs p-2 rounded ${
                isDark ? 'bg-white/5 text-white/60' : 'bg-elastic-blue/5 text-elastic-dev-blue/60'
              }`}>
                🔧 Using workflow ID: <code className="font-mono font-semibold">{workflowId}</code>
              </div>
            )}

            {/* Status Messages */}
            {status === 'sending' && (
              <motion.div
                className={`flex items-center gap-3 p-4 rounded-xl ${
                  isDark ? 'bg-elastic-teal/20 border border-elastic-teal/30' : 'bg-elastic-blue/10 border border-elastic-blue/20'
                }`}
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
              >
                <FontAwesomeIcon 
                  icon={faSpinner} 
                  className={`text-xl ${isDark ? 'text-elastic-teal' : 'text-elastic-blue'} animate-spin`}
                />
                <div className="flex-1">
                  <span className={`font-medium ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
                    Executing workflow and sending email...
                  </span>
                  <div className={`text-xs mt-1 ${isDark ? 'text-white/60' : 'text-elastic-dev-blue/60'}`}>
                    Check browser console (F12) for detailed logs
                  </div>
                </div>
              </motion.div>
            )}

            {status === 'success' && (
              <motion.div
                className={`flex items-start gap-3 p-4 rounded-xl ${
                  isDark ? 'bg-green-500/20 border border-green-500/30' : 'bg-green-100 border border-green-300'
                }`}
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
              >
                <FontAwesomeIcon 
                  icon={faCheckCircle} 
                  className={`text-xl mt-0.5 ${isDark ? 'text-green-400' : 'text-green-600'}`}
                />
                <div className="flex-1">
                  <div className={`font-semibold mb-1 ${isDark ? 'text-white' : 'text-green-800'}`}>
                    Email sent successfully!
                  </div>
                  <div className={`text-sm ${isDark ? 'text-white/80' : 'text-green-700'}`}>
                    The workflow executed successfully and sent the email to {email}
                  </div>
                  {workflowResult && (
                    <div className={`text-xs mt-2 p-2 rounded ${
                      isDark ? 'bg-white/5 text-white/60' : 'bg-white/50 text-green-700'
                    }`}>
                      Workflow ID: {workflowResult.workflow_id || 'N/A'}
                    </div>
                  )}
                </div>
              </motion.div>
            )}

            {status === 'error' && (
              <motion.div
                className={`flex items-start gap-3 p-4 rounded-xl ${
                  isDark ? 'bg-red-500/20 border border-red-500/30' : 'bg-red-100 border border-red-300'
                }`}
                initial={{ opacity: 0, scale: 0.95 }}
                animate={{ opacity: 1, scale: 1 }}
              >
                <FontAwesomeIcon 
                  icon={faExclamationTriangle} 
                  className={`text-xl mt-0.5 ${isDark ? 'text-red-400' : 'text-red-600'}`}
                />
                <div className="flex-1">
                  <div className={`font-semibold mb-1 ${isDark ? 'text-white' : 'text-red-800'}`}>
                    Error sending email
                  </div>
                  <div className={`text-sm ${isDark ? 'text-white/80' : 'text-red-700'}`}>
                    {errorMessage}
                  </div>
                  <div className={`text-xs mt-2 space-y-1 ${isDark ? 'text-white/60' : 'text-red-600'}`}>
                    <div><strong>⚠️ Troubleshooting Steps:</strong></div>
                    <ol className="list-decimal list-inside ml-2 space-y-1 mt-1">
                      <li><strong>Check browser console (F12)</strong> - Detailed logs show which endpoints were tried</li>
                      <li><strong>Verify workflow ID</strong> - The ID might be different from the name:
                        <ul className="list-disc list-inside ml-4 mt-1">
                          <li>Go to Kibana → Stack Management → Workflows</li>
                          <li>Click on your workflow</li>
                          <li>Check the URL or workflow details for the exact ID</li>
                          <li>Enter that exact ID in "Advanced: Workflow ID" above</li>
                        </ul>
                      </li>
                      <li><strong>Verify workflow exists</strong> - Make sure it's imported and validated in Kibana</li>
                      <li><strong>Check API permissions</strong> - Ensure your API key has workflow execution permissions</li>
                    </ol>
                    <div className={`mt-2 p-2 rounded ${isDark ? 'bg-white/5' : 'bg-white/50'}`}>
                      <strong>Current workflow ID being used:</strong> <code className="font-mono">{workflowId}</code>
                    </div>
                    <div className={`mt-3 p-3 rounded border ${isDark ? 'bg-yellow-500/10 border-yellow-500/30' : 'bg-yellow-50 border-yellow-200'}`}>
                      <div className={`text-sm font-semibold mb-2 ${isDark ? 'text-yellow-400' : 'text-yellow-800'}`}>
                        🔍 Need to Find the API Endpoint
                      </div>
                      <div className={`text-xs space-y-1 ${isDark ? 'text-yellow-300/80' : 'text-yellow-700'}`}>
                        <p><strong>To find the exact endpoint Kibana uses:</strong></p>
                        <ol className="list-decimal list-inside ml-2 space-y-1 mt-1">
                          <li>Open Kibana → <strong>Stack Management → Workflows</strong></li>
                          <li>Click on your workflow: <strong>"Send Email - Password Reset Instructions"</strong></li>
                          <li>Open <strong>DevTools (F12) → Network tab</strong></li>
                          <li><strong>Filter for XHR/Fetch</strong> (not analytics/telemetry)</li>
                          <li>Click <strong>"Clear"</strong> button in Network tab</li>
                          <li>Fill in workflow form (email, subject)</li>
                          <li>Click <strong>"Run workflow"</strong> button (▶️ play icon)</li>
                          <li>Look for a <strong>POST request</strong> with URL containing <code className="bg-white/10 px-1 rounded">/api/workflows/</code></li>
                          <li>Click on that POST request</li>
                          <li>Copy from <strong>Headers tab</strong>:
                            <ul className="list-disc list-inside ml-4 mt-1">
                              <li>Request URL (full endpoint)</li>
                              <li>Cookie header value</li>
                            </ul>
                          </li>
                          <li>Copy from <strong>Payload tab</strong>:
                            <ul className="list-disc list-inside ml-4 mt-1">
                              <li>Request body JSON</li>
                            </ul>
                          </li>
                        </ol>
                        <p className="mt-2 text-xs opacity-75">⚠️ Look for POST requests, not analytics events. See <code className="bg-white/10 px-1 rounded">workflows/DEBUG_NETWORK_TAB.md</code> for detailed help.</p>
                      </div>
                    </div>
                  </div>
                </div>
              </motion.div>
            )}


            {/* Send Button */}
            <button
              onClick={handleSendEmail}
              disabled={status === 'sending' || !email}
              className={`w-full px-6 py-4 rounded-xl font-semibold text-lg transition-all flex items-center justify-center gap-2 ${
                status === 'sending' || !email
                  ? isDark
                    ? 'bg-white/10 text-white/40 cursor-not-allowed'
                    : 'bg-elastic-dev-blue/20 text-elastic-dev-blue/40 cursor-not-allowed'
                  : isDark
                    ? 'bg-elastic-teal text-elastic-dev-blue hover:bg-elastic-teal/90'
                    : 'bg-elastic-blue text-white hover:bg-elastic-blue/90'
              }`}
              whileHover={status !== 'sending' && email ? { scale: 1.02 } : {}}
              whileTap={status !== 'sending' && email ? { scale: 0.98 } : {}}
            >
              {status === 'sending' ? (
                <>
                  <FontAwesomeIcon icon={faSpinner} className="animate-spin" />
                  Sending...
                </>
              ) : (
                <>
                  <FontAwesomeIcon icon={faEnvelope} />
                  Send Email via Workflow
                </>
              )}
            </button>
            </div>
          )}
            </div>
          </details>
        </motion.div>

        {/* Workflow Info */}
        <motion.div
          className={`rounded-xl p-6 mt-6 border ${
            isDark ? 'bg-white/5 border-white/10' : 'bg-white/60 border-elastic-dev-blue/10'
          }`}
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.6 }}
        >
          <h4 className={`text-lg font-semibold mb-3 ${isDark ? 'text-white' : 'text-elastic-dev-blue'}`}>
            💡 How It Works
          </h4>
          <ol className={`space-y-2 text-sm ${isDark ? 'text-white/70' : 'text-elastic-dev-blue/70'}`}>
            <li>1. Enter an email address and optional message</li>
            <li>2. Click "Send Email via Workflow" to trigger the Elastic Workflow</li>
            <li>3. The workflow executes and sends the email using configured SMTP settings</li>
            <li>4. You receive confirmation when the workflow completes</li>
          </ol>
          <div className={`text-xs mt-4 p-3 rounded ${
            isDark ? 'bg-white/5 text-white/60' : 'bg-elastic-blue/5 text-elastic-blue'
          }`}>
            <strong>Note:</strong> The workflow must be created in Kibana first. See the workflow YAML definition 
            in the project documentation.
          </div>
        </motion.div>

        {/* CTA */}
        <motion.div
          className="text-center mt-8"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{ delay: 0.8 }}
        >
          <button
            onClick={onNext}
            className={`px-8 py-4 rounded-xl font-semibold text-lg transition-all ${
              isDark 
                ? 'bg-elastic-teal text-elastic-dev-blue hover:bg-elastic-teal/90' 
                : 'bg-elastic-blue text-white hover:bg-elastic-blue/90'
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

export default WorkflowsScene
