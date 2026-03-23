# Alternative Solutions for Workflow Execution

## Current Issue

The workflow API requires Kibana session cookies, but browsers won't send cookies from Kibana's domain (`nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com`) to `localhost:5173` due to browser security (same-origin policy).

## Alternative Solutions

### Option 1: Serve App from Kibana Domain (Best for Production)

**How it works:**
- Deploy the presentation app to be served from Kibana's domain
- Cookies will work automatically since it's the same origin

**Implementation:**
- Use Kibana's plugin system or serve static files from Kibana
- Or use a reverse proxy that serves both Kibana and your app from the same domain
- Or deploy to a subdomain that shares cookies with Kibana

**Pros:**
- Cookies work automatically
- No manual cookie copying needed
- Best user experience

**Cons:**
- Requires deployment/infrastructure changes
- More complex setup

### Option 2: Use Kibana UI Directly (Current Workaround)

**How it works:**
- Provide a button that opens Kibana workflow page in a new tab
- Users execute workflows directly in Kibana UI

**Implementation:**
- Already implemented as "Open Workflow in Kibana" button
- Users fill form and click "Run workflow" in Kibana

**Pros:**
- Works immediately
- No authentication issues
- Simple

**Cons:**
- Requires switching tabs
- Less integrated experience

### Option 3: Embed Kibana Workflow UI in Iframe

**How it works:**
- Embed the Kibana workflow execution page in an iframe
- Users interact with Kibana UI directly within your app

**Implementation:**
```jsx
<iframe 
  src={`${KIBANA_URL}/app/workflows/workflow-${workflowId}`}
  style={{ width: '100%', height: '600px', border: 'none' }}
  title="Workflow Execution"
/>
```

**Pros:**
- Integrated experience
- Cookies work (iframe can access parent domain cookies in some cases)
- Users stay in your app

**Cons:**
- Iframe security restrictions might block it
- Kibana might have X-Frame-Options header preventing embedding
- Less control over UI

**Note:** Kibana might block iframe embedding for security. Test if this works.

### Option 4: Server-Side Proxy with Session Management

**How it works:**
- Create a backend server that:
  1. Authenticates with Kibana (gets session cookie)
  2. Stores the session
  3. Proxies workflow execution requests
  4. Your frontend calls your backend, which calls Kibana

**Implementation:**
- Backend API endpoint: `POST /api/execute-workflow`
- Backend authenticates with Kibana (login API)
- Backend stores session cookie server-side
- Frontend calls backend, backend calls Kibana

**Pros:**
- Cookies handled server-side
- No manual cookie copying
- More secure (cookies never exposed to frontend)

**Cons:**
- Requires backend server
- More complex architecture
- Need to handle session expiration

### Option 5: OAuth/Token-Based Authentication

**How it works:**
- Use Kibana's OAuth or token-based auth (if available)
- Get an access token instead of using session cookies

**Implementation:**
- Check if Kibana supports OAuth or API tokens
- Authenticate once, get token
- Use token for all API calls

**Pros:**
- No cookie issues
- Standard authentication pattern
- Tokens can be long-lived

**Cons:**
- May not be available in Kibana
- Requires OAuth setup
- More complex

### Option 6: Browser Extension (Advanced)

**How it works:**
- Create a browser extension that:
  1. Intercepts cookies from Kibana domain
  2. Makes them available to localhost
  3. Or proxies requests

**Pros:**
- Could work automatically
- No manual steps

**Cons:**
- Requires browser extension development
- Users must install extension
- Complex

## Recommended Approach

For a **demo/presentation**, I recommend:

1. **Primary**: Use the "Open Workflow in Kibana" button (already implemented)
   - Simple, works immediately
   - No authentication issues

2. **Secondary**: Manual cookie entry (current implementation)
   - For users who want API integration
   - Works but requires manual step

3. **Future**: If this becomes a production feature:
   - Option 1: Serve app from Kibana domain
   - Option 4: Server-side proxy with session management

## Quick Test: Iframe Approach

Want to try the iframe approach? I can add it as an option. It might work if Kibana allows iframe embedding.
