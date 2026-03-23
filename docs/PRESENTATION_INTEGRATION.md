# Presentation Integration Guide

This guide explains how the ODS demo is integrated into the interactive presentation app.

## Overview

The presentation app is a React/Vite application with multiple interactive scenes. We've added a new **ODS Demo Scene** that showcases the Operational Data Store capabilities.

## New Scene: ODS Demo

### Location
- **File:** `presentation-app/presentation-app-main/src/scenes/ODSDemoScene.jsx`
- **Added to:** `presentation-app/presentation-app-main/src/App.jsx`

### Features

The ODS Demo scene displays:

1. **Four Feature Cards:**
   - **IT Service Ticketing** - 50,000+ tickets analyzed
   - **Real-time Analytics** - Dashboards & visualizations
   - **AI Assistant** - Natural language queries
   - **Knowledge Base** - Self-service chatbot

2. **Demo Scenarios:**
   - Ticket Analytics queries
   - Self-Service Chatbot examples
   - Resolution Insights
   - Deflection Analysis

3. **Key Metrics Banner:**
   - 50K+ Tickets Analyzed
   - 60%+ Chatbot Deflection
   - <5s Response Time
   - 2 AI Agents

4. **Live Links:**
   - Each feature card links to Kibana
   - Direct links to Discover, Dashboards, Agent Builder, Knowledge Base

## Integration Steps

### 1. Scene Added to App

The scene is registered in `App.jsx`:

```javascript
import ODSDemoScene from './scenes/ODSDemoScene'

const scenes = [
  // ... other scenes
  { 
    id: 'ods-demo', 
    component: ODSDemoScene, 
    title: 'ODS Demo', 
    description: 'Live Operational Data Store demonstration', 
    duration: '10 min' 
  },
  // ... more scenes
]
```

### 2. Scene Position

The ODS Demo scene appears:
- **After:** Services & Support scene
- **Before:** Next Steps scene

This placement allows you to:
1. Showcase Elastic capabilities
2. Demonstrate live ODS demo
3. Transition to next steps

### 3. Customization

#### Update Kibana URLs

Edit `ODSDemoScene.jsx` to update Kibana links:

```javascript
const demoFeatures = [
  {
    // ...
    link: 'https://your-cluster.kb.region.aws.elastic-cloud.com/app/kibana#/discover'
  },
  // ...
]
```

#### Update Metrics

Modify the metrics in the scene:

```javascript
const demoFeatures = [
  {
    metrics: [
      { label: 'Total Tickets', value: '50,000+' },
      // Update these values
    ]
  }
]
```

#### Update Use Cases

Modify demo scenarios:

```javascript
const useCases = [
  {
    title: 'Ticket Analytics',
    example: '"What tickets were submitted in the last week?"',
    // Update examples
  }
]
```

## Presentation Flow

### Recommended Order

1. **Hero** - Introduction
2. **Agenda** - Overview
3. **Team** - Introductions
4. **About Elastic** - Company overview
5. **Business Value** - Desired outcomes
6. **Challenges** - Problem patterns
7. **Data Explosion** - Data challenge
8. **Unified Strategy** - Consolidation approach
9. **Platform** - Capabilities
10. **ODS Demo** ⭐ - **Live demonstration**
11. **Next Steps** - Path forward

### Scene Settings

You can customize the presentation using the **Settings Panel** (⚙️ icon):

- **Toggle scenes** on/off
- **Reorder scenes** via drag-and-drop
- **Set durations** for time management
- **Hide from agenda** if needed

## Demo Links

### Kibana URLs

Update these URLs in `ODSDemoScene.jsx`:

1. **Discover (Tickets):**
   ```
   https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/kibana#/discover
   ```

2. **Dashboards:**
   ```
   https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/kibana#/dashboards
   ```

3. **Agent Builder:**
   ```
   https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/ml/ai_assistants
   ```

4. **Knowledge Base:**
   ```
   https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/ml/knowledge_base
   ```

### Direct Agent Links

You can also link directly to specific agents:

- **ODS Analytics Assistant:**
  ```
  /app/ml/ai_assistants/ods-analytics-assistant
  ```

- **Ticket Submission Assistant:**
  ```
  /app/ml/ai_assistants/ods-ticket-submission-assistant
  ```

## Running the Presentation

### Development

```bash
cd presentation-app/presentation-app-main
npm install
npm run dev
```

### Production Build

```bash
npm run build
npm run preview
```

### Navigation

- **Arrow Keys** / **Space** - Next scene
- **Backspace** - Previous scene
- **Number Keys (1-9, 0)** - Jump to scene
- **Click scene names** - Navigate directly

## Customization Options

### Colors

The scene uses Elastic brand colors defined in `tailwind.config.js`:
- Blue: `#0B64DD`
- Teal: `#48EFCF`
- Pink: `#F04E98`
- Yellow: `#FEC514`

### Theme

The scene supports dark/light themes:
- Toggle via button in bottom-left corner
- Automatically adapts colors and contrast

### Animations

Uses Framer Motion for smooth transitions:
- Staggered card animations
- Hover effects
- Click interactions

## Embedding Live Demos

### Option 1: Links (Current)

The scene currently uses **external links** to Kibana. Users click to open in new tab.

### Option 2: Embedded iframes (Future)

You could embed Kibana views directly:

```jsx
<iframe 
  src="https://your-cluster.kb.region.aws.elastic-cloud.com/app/kibana#/discover"
  className="w-full h-96 rounded-xl"
  title="Kibana Discover"
/>
```

**Note:** Kibana may require authentication, so iframes might not work without proper setup.

### Option 3: Screenshots

For offline presentations, replace links with screenshots:

```jsx
<img 
  src="/screenshots/kibana-dashboard.png" 
  alt="Kibana Dashboard"
  className="rounded-xl"
/>
```

## Best Practices

1. **Test Links** - Verify all Kibana URLs work before presentation
2. **Update Metrics** - Keep metrics current with actual data
3. **Practice Flow** - Rehearse the demo flow
4. **Backup Plan** - Have screenshots ready if live demo fails
5. **Time Management** - Set appropriate duration (10 min recommended)

## Next Steps

1. ✅ ODS Demo scene created
2. ⏭️ Update Kibana URLs for your cluster
3. ⏭️ Test all links
4. ⏭️ Customize metrics and examples
5. ⏭️ Practice presentation flow
6. ⏭️ Add screenshots as backup

## Files Modified

- `presentation-app/presentation-app-main/src/scenes/ODSDemoScene.jsx` - New scene component
- `presentation-app/presentation-app-main/src/App.jsx` - Scene registration

## Related Documentation

- [Presentation App README](../presentation-app/presentation-app-main/README.md)
- [ODS Demo Setup](../docs/TICKET_SUBMISSION_CHATBOT_SETUP.md)
- [Demo Scenarios](../docs/DEMO_SCENARIOS.md)
