# How to Get Your Kibana Session Cookie

The session cookie (`sid`) is needed for API-based workflow execution. Here's how to get it:

## Step-by-Step Instructions

### 1. Open Kibana
- Go to: https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com:9243
- **Log in** if you're not already logged in:
  - Username: `logen`
  - Password: `changeme`

### 2. Open Browser DevTools
- Press **F12** (or right-click → Inspect)
- Or: **Cmd+Option+I** (Mac) / **Ctrl+Shift+I** (Windows)

### 3. Go to Application Tab
- Click the **"Application"** tab at the top of DevTools
- (If you don't see it, click the **>>** icon to see more tabs)

### 4. Navigate to Cookies
- In the left sidebar, expand **"Cookies"**
- Click on: **`https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com:9243`**

### 5. Find the Session Cookie
- Look for a cookie named **`sid`**
- It will be a long string starting with `Fe26.2**...`

### 6. Copy the Cookie Value
- Click on the **`sid`** cookie row
- In the details panel on the right, find the **"Value"** field
- **Copy the entire value** (it's very long - starts with `Fe26.2**` and ends with a long string)

### 7. Paste in Presentation App
- Go back to your presentation app
- Expand **"Advanced: Workflow ID"**
- Paste the cookie value into **"Kibana Session Cookie"** field
- Click **"Send Email via Workflow"**

## Visual Guide

```
DevTools (F12)
  └─ Application Tab
      └─ Cookies (left sidebar)
          └─ https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com:9243
              └─ sid (cookie name)
                  └─ Value: Fe26.2**... (copy this entire value)
```

## What the Cookie Looks Like

The `sid` cookie value will look something like:
```
Fe26.2**45d0bc2d616a0c9ad4ec6dfe705cdb0dcf43e32bb9515885ebc627b0174a29b4*j_0NJDLv851b4g6zlHqBbg*Hz2FX3IQLLAUGciGCc7fmXEeUX96gwf3qHVAz4Uxy42bNJGKtzk35kmtwazx3V4diLVBk7Url5UueTgRTanZrtUYVBSZZu5iJ89-6zWNuiOhFbhavWdGXpCLE220TvoK4sY1D0NJvRZ_ZF6d16jKoj39LCp7Ajyy5Lronhv_3a_jFqkD6-iyZp_EVT7xXAVakB2dueHJjtzKoKdbNgZLraLYLqU8loOVKi4u5-nxPAnjfP6vLRSqJN8etc2fIbI_**88348feb0d52216ca3b003398cdefbfd4d66401c8ad690ce414ae0bd42a4e351*OjiO_ITyZ1S7bS89nFrOn0ClZcP2Xu1eLFylBsb8opU
```

**Important:** Copy the **entire value** - it's one long string with no spaces.

## Alternative: Get from Network Tab

If you can't find it in Application tab:

1. Open **Network** tab in DevTools
2. Make any request to Kibana (refresh the page or navigate)
3. Click on any request
4. Go to **Headers** tab
5. Find **Request Headers** section
6. Look for **`Cookie:`** header
7. Find the `sid=...` part and copy just the value after `sid=`

## Cookie Expiration

⚠️ **Important:** Session cookies expire! If it stops working:
- The cookie expired (usually after inactivity or time limit)
- Get a fresh one by following the steps above again
- Make sure you're logged into Kibana when copying

## Quick Copy Method

1. Open Kibana → F12 → Application → Cookies
2. Find `sid` cookie
3. Double-click the **Value** field
4. **Cmd+A** (Mac) or **Ctrl+A** (Windows) to select all
5. **Cmd+C** (Mac) or **Ctrl+C** (Windows) to copy
6. Paste into presentation app

That's it! Once you paste the cookie, the API execution should work.
