# Troubleshooting Guide

## Node Version Issues

### Problem
```
npm WARN EBADENGINE Unsupported engine {
npm WARN EBADENGINE   package: '@fortawesome/react-fontawesome@3.2.0',
npm WARN EBADENGINE   required: { node: '>=20' },
npm WARN EBADENGINE   current: { node: 'v18.17.1', npm: '9.6.7' }
npm WARN EBADENGINE }
```

### Solution Options

#### Option 1: Upgrade Node (Recommended)

**Using nvm (Node Version Manager):**
```bash
# Install nvm if you don't have it
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.39.0/install.sh | bash

# Install and use Node 20
nvm install 20
nvm use 20

# Verify
node --version  # Should show v20.x.x

# Reinstall dependencies
npm install
npm run dev
```

**Using Homebrew (macOS):**
```bash
brew install node@20
brew link node@20
node --version  # Verify
npm install
npm run dev
```

#### Option 2: Use Compatible Package Version (Current)

The `package.json` has been updated to use `@fortawesome/react-fontawesome@^0.2.0` which supports Node 18, but this version is deprecated.

**To use this:**
```bash
npm install
npm run dev
```

**Note:** You'll see a deprecation warning, but it should work.

## esbuild Service Error

### Problem
```
Error: The service was stopped
at /Users/.../node_modules/esbuild/lib/main.js:968:34
```

### Solutions

1. **Rebuild esbuild:**
```bash
npm rebuild esbuild
```

2. **Clear cache and reinstall:**
```bash
rm -rf node_modules package-lock.json
npm install
```

3. **Check architecture:**
If you're on Apple Silicon (M1/M2), ensure you're using the correct esbuild binary:
```bash
npm rebuild esbuild --platform=darwin --arch=arm64
```

4. **Update Vite:**
```bash
npm install vite@latest
```

## General Troubleshooting

### Clear Everything and Reinstall
```bash
rm -rf node_modules package-lock.json
npm cache clean --force
npm install
npm run dev
```

### Check for Port Conflicts
If port 5173 is already in use:
```bash
# Find process using port 5173
lsof -ti:5173

# Kill it
kill -9 $(lsof -ti:5173)

# Or use a different port
npm run dev -- --port 3000
```

### Check Node/npm Versions
```bash
node --version  # Should be >=18 (>=20 recommended)
npm --version   # Should be >=9
```

## Still Having Issues?

1. Check Node version compatibility
2. Try upgrading to Node 20+
3. Clear node_modules and reinstall
4. Check for platform-specific issues (M1/M2 Macs)
5. Review error messages carefully
