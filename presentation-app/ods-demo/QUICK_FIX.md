# Quick Fix for CORS Error

## The Problem
"Failed to fetch" error = CORS issue (browser blocking cross-origin requests)

## The Fix ✅

I've added a **Vite proxy** that handles CORS automatically.

## What You Need to Do

### 1. Restart the Dev Server

**Important:** The proxy only works when Vite dev server is running!

```bash
cd presentation-app/ods-demo

# Stop current server (Ctrl+C if running)
# Then restart:
npm run dev
```

### 2. Test the Chatbot

1. Open browser to `http://localhost:5173`
2. Navigate to chatbot scene
3. Click chatbot button
4. Ask a question
5. Should work now! ✅

## How It Works

**Before (CORS error):**
```
Browser → Kibana API ❌ (blocked by CORS)
```

**After (with proxy):**
```
Browser → Vite Proxy → Kibana API ✅ (no CORS!)
```

The proxy runs on the same origin as your app, so no CORS issues!

## Verify It's Working

Check browser DevTools → Network tab:
- ✅ Should see requests to `localhost:5173/api/...`
- ❌ Should NOT see direct calls to Kibana URL

## Still Having Issues?

1. **Make sure .env file exists:**
   ```bash
   cat .env
   ```

2. **Restart dev server** (proxy needs restart)

3. **Check vite.config.js** has proxy configuration

4. **Check browser console** for specific error messages

## Files Updated

- ✅ `vite.config.js` - Added proxy configuration
- ✅ `ChatbotWidget.jsx` - Uses proxy in development
- ✅ `.env` - Your credentials configured

**Restart the dev server and try again!**
