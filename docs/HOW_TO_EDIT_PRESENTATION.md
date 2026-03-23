# How to Edit Presentation Content

This guide shows you how to customize the presentation content, especially the ODS Demo scene.

## Quick Start

### 1. Open the Scene File

The ODS Demo scene is located at:
```
presentation-app/presentation-app-main/src/scenes/ODSDemoScene.jsx
```

### 2. Edit Content

Open the file in your editor and modify the data objects.

## Editing ODS Demo Scene

### Update Feature Cards

Find the `demoFeatures` array (around line 17) and edit:

```javascript
const demoFeatures = [
  {
    id: 'ticketing',
    title: 'IT Service Ticketing',        // ← Change title
    description: '50,000+ tickets analyzed', // ← Change description
    icon: faTicket,                        // ← Change icon (see icons below)
    color: '#0B64DD',                      // ← Change color
    metrics: [
      { label: 'Total Tickets', value: '50,000+' },  // ← Update metrics
      { label: 'Categories', value: '5' },
      { label: 'Avg Resolution', value: '2.5 hrs' }
    ],
    link: 'https://your-cluster.kb.region.aws.elastic-cloud.com/app/kibana#/discover' // ← Update Kibana URL
  },
  // ... more features
]
```

### Update Demo Scenarios

Find the `useCases` array (around line 60) and edit:

```javascript
const useCases = [
  {
    title: 'Ticket Analytics',                    // ← Change title
    description: 'Query ticket data with natural language', // ← Change description
    example: '"What tickets were submitted in the last week?"', // ← Change example
    icon: faTicket                                // ← Change icon
  },
  // ... more use cases
]
```

### Update Key Metrics

Find the metrics banner section (around line 200) and edit:

```javascript
<div className="grid md:grid-cols-4 gap-6 text-center">
  <div>
    <div className="text-3xl font-bold mb-1">50K+</div>  {/* ← Change value */}
    <div className="text-sm">Tickets Analyzed</div>        {/* ← Change label */}
  </div>
  <div>
    <div className="text-3xl font-bold mb-1">60%+</div>   {/* ← Change value */}
    <div className="text-sm">Chatbot Deflection</div>      {/* ← Change label */}
  </div>
  // ... more metrics
</div>
```

## Available Icons

You can use any FontAwesome icon. Common ones:

```javascript
import { 
  faTicket,           // Ticket icon
  faChartLine,        // Chart icon
  faRobot,            // Robot/AI icon
  faDatabase,         // Database icon
  faUsers,            // Users icon
  faClock,            // Clock icon
  faCheckCircle,      // Checkmark icon
  faArrowRight,       // Arrow icon
  faExternalLinkAlt,  // External link icon
  faSearch,           // Search icon
  faCog,              // Settings icon
  faBell,             // Notification icon
  // ... see https://fontawesome.com/icons for more
} from '@fortawesome/free-solid-svg-icons'
```

## Editing Other Scenes

### Scene Files Location

All scenes are in:
```
presentation-app/presentation-app-main/src/scenes/
```

### Common Scenes to Edit

1. **HeroScene.jsx** - Opening slide
   - Edit tagline, search text, etc.

2. **AgendaScene.jsx** - Agenda slide
   - Automatically generated from scene list in `App.jsx`

3. **TeamScene.jsx** - Team introductions
   - Edit team members (or use Settings Panel in UI)

4. **NextStepsScene.jsx** - Final slide
   - Edit journey steps, de-risking options

### Scene Order and Visibility

Edit `presentation-app/presentation-app-main/src/App.jsx`:

```javascript
const scenes = [
  { id: 'hero', component: HeroScene, title: 'Introduction', hideFromAgenda: true },
  { id: 'agenda', component: AgendaScene, title: 'Agenda', hideFromAgenda: true },
  { id: 'ods-demo', component: ODSDemoScene, title: 'ODS Demo', description: 'Live demo', duration: '10 min' },
  // ... reorder or add/remove scenes
]
```

## Updating Kibana URLs

### Find Your Kibana URL

Your Kibana URL format:
```
https://your-cluster.kb.region.aws.elastic-cloud.com
```

### Update Links in ODS Demo Scene

Replace all instances of:
```javascript
'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com'
```

With your cluster URL:
```javascript
'https://your-cluster.kb.region.aws.elastic-cloud.com'
```

### Common Kibana Paths

- **Discover:** `/app/kibana#/discover`
- **Dashboards:** `/app/kibana#/dashboards`
- **Agent Builder:** `/app/ml/ai_assistants`
- **Knowledge Base:** `/app/ml/knowledge_base`
- **Specific Agent:** `/app/ml/ai_assistants/ods-analytics-assistant`

## Editing Colors

### Elastic Brand Colors

Colors are defined in `tailwind.config.js`:

```javascript
colors: {
  elastic: {
    blue: '#0B64DD',      // Primary blue
    teal: '#48EFCF',      // Accent teal
    pink: '#F04E98',      // Accent pink
    yellow: '#FEC514',    // Accent yellow
    // ... more colors
  }
}
```

### Use in Components

```javascript
// In component
style={{ color: '#0B64DD' }}  // Direct hex
className="text-elastic-blue"   // Tailwind class
```

## Editing Text Content

### Headers

```javascript
<h2 className="text-headline text-5xl font-extrabold">
  Your Title Here
</h2>
```

### Body Text

```javascript
<p className="text-body text-lg">
  Your description here
</p>
```

### Eyebrow Text (small label above title)

```javascript
<span className="text-eyebrow text-sm">
  Your Label
</span>
```

## Adding New Content Sections

### Add a New Feature Card

In `ODSDemoScene.jsx`, add to `demoFeatures` array:

```javascript
{
  id: 'new-feature',
  title: 'New Feature',
  description: 'Description here',
  icon: faSearch,  // Choose icon
  color: '#48EFCF', // Choose color
  metrics: [
    { label: 'Metric 1', value: '100+' },
    { label: 'Metric 2', value: '50%' }
  ],
  link: 'https://your-kibana-url'
}
```

### Add a New Use Case

In `useCases` array:

```javascript
{
  title: 'New Use Case',
  description: 'Description here',
  example: '"Example query here"',
  icon: faSearch
}
```

## Live Editing

### Development Server

```bash
cd presentation-app/presentation-app-main
npm run dev
```

The app will auto-reload when you save changes!

### Hot Reload

- Save file → See changes instantly
- No need to restart server
- Browser auto-refreshes

## Testing Changes

1. **Save file** - Changes auto-reload
2. **Navigate to scene** - Use arrow keys or click scene name
3. **Check appearance** - Verify colors, text, links
4. **Test links** - Click to ensure Kibana URLs work
5. **Test responsiveness** - Resize browser window

## Common Customizations

### Change Scene Title

In `App.jsx`:
```javascript
{ id: 'ods-demo', component: ODSDemoScene, title: 'Your New Title', ... }
```

### Change Duration

In `App.jsx`:
```javascript
{ id: 'ods-demo', ..., duration: '15 min' }
```

### Hide from Agenda

In `App.jsx`:
```javascript
{ id: 'ods-demo', ..., hideFromAgenda: true }
```

### Reorder Scenes

Drag scenes in `App.jsx` array, or use Settings Panel (⚙️) in UI.

## Best Practices

1. **Backup First** - Copy files before major changes
2. **Test Links** - Verify all Kibana URLs work
3. **Keep Metrics Current** - Update numbers regularly
4. **Use Consistent Colors** - Stick to Elastic brand colors
5. **Test Responsiveness** - Check on different screen sizes

## File Structure Reference

```
presentation-app/presentation-app-main/
├── src/
│   ├── scenes/
│   │   ├── ODSDemoScene.jsx      ← Edit ODS demo content
│   │   ├── HeroScene.jsx         ← Edit hero slide
│   │   ├── NextStepsScene.jsx    ← Edit final slide
│   │   └── ...                   ← Other scenes
│   ├── App.jsx                   ← Edit scene order/config
│   └── index.css                 ← Global styles
├── tailwind.config.js            ← Color definitions
└── package.json                  ← Dependencies
```

## Quick Reference

| What to Edit | File | Location |
|-------------|------|----------|
| ODS Demo Content | `ODSDemoScene.jsx` | `src/scenes/` |
| Scene Order | `App.jsx` | `src/` |
| Colors | `tailwind.config.js` | Root |
| Team Members | Settings Panel | UI (or `TeamScene.jsx`) |
| Kibana URLs | `ODSDemoScene.jsx` | `demoFeatures` array |

## Need Help?

- Check `TROUBLESHOOTING.md` for common issues
- Review `PRESENTATION_INTEGRATION.md` for integration details
- See React/Framer Motion docs for advanced customization
