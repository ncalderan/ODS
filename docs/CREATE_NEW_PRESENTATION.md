# Creating a New Presentation

This guide shows you how to create a new presentation app, either as a copy of the existing one or from scratch.

## Option 1: Copy Existing Presentation (Recommended)

### Quick Copy

```bash
# Copy the entire presentation app
cp -r presentation-app/presentation-app-main presentation-app/my-new-presentation

# Navigate to new presentation
cd presentation-app/my-new-presentation

# Install dependencies
npm install

# Update package.json name
# Change "name": "elastic-presentation" to "name": "my-new-presentation"

# Start dev server
npm run dev
```

### Customize

1. **Update package.json:**
   ```json
   {
     "name": "my-new-presentation",
     "version": "1.0.0"
   }
   ```

2. **Edit scenes** in `src/scenes/`
3. **Update App.jsx** to customize scene order
4. **Change branding** in `tailwind.config.js`

## Option 2: Create from Scratch

### Initialize New Project

```bash
# Create new directory
mkdir my-new-presentation
cd my-new-presentation

# Initialize npm project
npm init -y

# Install dependencies
npm install react react-dom
npm install -D vite @vitejs/plugin-react
npm install framer-motion
npm install tailwindcss postcss autoprefixer
npm install @fortawesome/react-fontawesome @fortawesome/fontawesome-svg-core @fortawesome/free-solid-svg-icons

# Initialize Tailwind
npx tailwindcss init -p
```

### Copy Base Structure

Copy these from existing presentation:
- `src/App.jsx` - Main app structure
- `src/index.css` - Global styles
- `src/context/` - Theme context
- `src/components/` - Reusable components
- `vite.config.js` - Vite configuration
- `tailwind.config.js` - Tailwind config

### Create Your First Scene

```javascript
// src/scenes/MyScene.jsx
import { motion } from 'framer-motion'
import { useTheme } from '../context/ThemeContext'

function MyScene() {
  const { theme } = useTheme()
  const isDark = theme === 'dark'

  return (
    <div className="scene">
      <div className="max-w-7xl mx-auto">
        <motion.h1
          className={`text-5xl font-bold ${isDark ? 'text-white' : 'text-black'}`}
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
        >
          My New Presentation
        </motion.h1>
      </div>
    </div>
  )
}

export default MyScene
```

## Option 3: ODS-Specific Presentation

Create a presentation focused entirely on the ODS demo.

### Structure

```
ods-presentation/
├── src/
│   ├── scenes/
│   │   ├── HeroScene.jsx           # ODS intro
│   │   ├── ProblemScene.jsx        # Why ODS?
│   │   ├── SolutionScene.jsx       # Elastic solution
│   │   ├── DataScene.jsx           # Data sources
│   │   ├── AnalyticsScene.jsx      # Analytics demo
│   │   ├── AgentScene.jsx          # AI agents demo
│   │   ├── ChatbotScene.jsx        # Chatbot demo
│   │   ├── MetricsScene.jsx        # Key metrics
│   │   └── NextStepsScene.jsx     # Next steps
│   ├── App.jsx
│   └── ...
```

### Quick Setup Script

I can create a script to set this up automatically. Would you like me to:
1. Create a new ODS-focused presentation?
2. Copy the existing one and customize it?
3. Create a template you can reuse?

## Option 4: Minimal Starter Template

Create a minimal presentation with just the essentials.

### Minimal Structure

```
minimal-presentation/
├── src/
│   ├── scenes/
│   │   └── Slide1.jsx
│   ├── App.jsx
│   ├── index.jsx
│   └── index.css
├── package.json
└── vite.config.js
```

## What Would You Like?

Tell me:
1. **Purpose:** What's the presentation for? (ODS demo, training, sales, etc.)
2. **Style:** Similar to existing or completely different?
3. **Content:** What scenes/slides do you need?
4. **Branding:** Elastic branding or custom?

I can create it for you!
