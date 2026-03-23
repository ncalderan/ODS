# Fix for Vite Module Error

If you're getting the error:
```
SyntaxError: Cannot use import statement outside a module
```

## Solution

The issue is usually resolved by:

1. **Clean reinstall:**
```bash
rm -rf node_modules package-lock.json
npm install
```

2. **If that doesn't work, try:**
```bash
npm rebuild vite
```

3. **Or use npx directly:**
```bash
npx vite
```

4. **If still having issues, check Node version:**
```bash
node --version  # Should be >=18
```

If you're on Node 18, you might need to upgrade to Node 20 for better compatibility with latest Vite.

## Alternative: Use the Working Presentation

If the ods-demo presentation has issues, you can use the original:

```bash
cd presentation-app/presentation-app-main
npm run dev
```

Then customize it as needed.
