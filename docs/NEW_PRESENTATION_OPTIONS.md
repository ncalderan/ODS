# New Presentation Options

You have several options for creating a new presentation:

## 🚀 Quick Start: Copy Existing Presentation

### Option A: Use the Script (Easiest)

```bash
# Run the script
./scripts/create-new-presentation.sh my-new-presentation

# Or specify name directly
./scripts/create-new-presentation.sh ods-demo
```

This will:
- Copy the entire presentation template
- Update package.json with new name
- Install dependencies
- Ready to customize!

### Option B: Manual Copy

```bash
# Copy presentation
cp -r presentation-app/presentation-app-main presentation-app/my-new-presentation

# Navigate and install
cd presentation-app/my-new-presentation
npm install

# Update name in package.json
# Change "elastic-presentation" to "my-new-presentation"
```

## 🎯 What Type of Presentation?

### 1. ODS-Focused Presentation

A presentation entirely focused on the ODS demo:

**Scenes:**
- Hero: ODS Introduction
- Problem: Why Operational Data Store?
- Solution: Elastic ODS Approach
- Data Sources: Ticketing, HR, etc.
- Analytics: Dashboards & Visualizations
- AI Agents: Natural Language Queries
- Chatbot: Self-Service Assistant
- Metrics: Key Performance Indicators
- Next Steps: Implementation Path

**I can create this for you!**

### 2. Custom Presentation

Tell me:
- **Purpose:** What's it for? (demo, training, sales, etc.)
- **Audience:** Who's watching?
- **Content:** What topics/scenes?
- **Style:** Similar to existing or different?

**I can build it!**

### 3. Minimal Starter

Just the basics - you add content:

```bash
# Minimal structure
my-presentation/
├── src/
│   ├── scenes/
│   │   └── Slide1.jsx
│   ├── App.jsx
│   └── index.jsx
```

**I can create this template!**

## 📋 What I Can Do

I can help you:

1. ✅ **Create ODS-specific presentation** - Focused on ODS demo
2. ✅ **Copy and customize** - Use existing as template
3. ✅ **Create from scratch** - Build new structure
4. ✅ **Add new scenes** - Create custom slides
5. ✅ **Customize branding** - Change colors, logos, etc.

## 🎨 Customization Options

### Scenes
- Add/remove scenes
- Reorder presentation flow
- Customize content per scene

### Branding
- Change colors (Elastic → your brand)
- Update logos
- Modify typography

### Features
- Add/remove features
- Customize navigation
- Modify animations

## 💡 Recommendations

### For ODS Demo:
Create a focused presentation with:
- ODS introduction
- Data sources showcase
- Live demo links
- Key metrics
- Next steps

### For General Use:
Copy existing and customize:
- Update scene content
- Change branding
- Modify flow

## 🚀 Next Steps

**Tell me:**
1. What type of presentation do you want?
2. What should it be called?
3. What scenes/content do you need?

**I'll create it for you!**

Or run:
```bash
./scripts/create-new-presentation.sh your-presentation-name
```

Then customize as needed!
