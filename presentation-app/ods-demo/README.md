# ODS Demo Presentation

A focused presentation showcasing the New York State Operational Data Store (ODS) powered by Elasticsearch and AI.

## 🎯 Purpose

This presentation is specifically designed to demonstrate the ODS capabilities:
- Why Operational Data Store?
- Elastic ODS Solution
- Live Demo
- Key Metrics & ROI
- Next Steps

## 🚀 Quick Start

```bash
# Navigate to presentation directory
cd presentation-app/ods-demo

# Install dependencies (if not already done)
npm install

# Start development server
npm run dev

# Build for production
npm run build
```

## 📊 Presentation Flow

1. **Hero** - ODS Introduction
2. **The Challenge** - Why Operational Data Store?
3. **The Solution** - Elastic ODS Platform
4. **Live Demo** - Interactive demonstration
5. **Key Metrics** - Impact and ROI
6. **Next Steps** - Implementation path

## 🎨 Scenes

### Custom ODS Scenes

- **ODSHeroScene** - Introduction to ODS
- **ProblemScene** - Challenges and problems
- **SolutionScene** - Elastic solution overview
- **ODSDemoScene** - Live demo with Kibana links
- **MetricsScene** - Key performance metrics
- **NextStepsScene** - Next steps and journey

## 🔧 Customization

### Update Kibana URLs

Edit `src/scenes/ODSDemoScene.jsx`:

```javascript
link: 'https://your-cluster.kb.region.aws.elastic-cloud.com/app/kibana#/discover'
```

### Update Metrics

Edit `src/scenes/MetricsScene.jsx`:

```javascript
const metrics = [
  { label: 'Tickets Analyzed', value: '50,000+' },
  // Update values here
]
```

### Update Content

- **Problem Scene:** Edit `src/scenes/ProblemScene.jsx`
- **Solution Scene:** Edit `src/scenes/SolutionScene.jsx`
- **Hero Scene:** Edit `src/scenes/ODSHeroScene.jsx`

## 📁 File Structure

```
ods-demo/
├── src/
│   ├── scenes/
│   │   ├── ODSHeroScene.jsx      # Introduction
│   │   ├── ProblemScene.jsx      # Challenges
│   │   ├── SolutionScene.jsx     # Solution
│   │   ├── ODSDemoScene.jsx      # Live demo
│   │   ├── MetricsScene.jsx      # Metrics
│   │   └── NextStepsScene.jsx    # Next steps
│   ├── App.jsx                   # Main app
│   └── ...
├── package.json
└── README.md
```

## 🎮 Navigation

- **Arrow Keys** / **Space** - Next scene
- **Backspace** - Previous scene
- **Number Keys (1-6)** - Jump to scene
- **Click scene names** - Navigate directly

## 🎨 Features

- **Elastic Brand Colors** - Blue, Teal, Pink, Yellow
- **Dark/Light Theme** - Toggle in bottom-left
- **Smooth Animations** - Framer Motion transitions
- **Interactive Cards** - Hover and click effects
- **Responsive Design** - Works on all screen sizes

## 📝 Editing Guide

See `docs/HOW_TO_EDIT_PRESENTATION.md` for detailed editing instructions.

## 🔗 Related Documentation

- [Presentation Integration Guide](../../docs/PRESENTATION_INTEGRATION.md)
- [How to Edit Presentation](../../docs/HOW_TO_EDIT_PRESENTATION.md)
- [ODS Demo Setup](../../docs/TICKET_SUBMISSION_CHATBOT_SETUP.md)

## 🎉 Ready to Present!

The presentation is ready to use. Update Kibana URLs and metrics, then you're good to go!
