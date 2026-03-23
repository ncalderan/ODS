#!/bin/bash

# Script to create a new presentation from the existing template

set -e

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${BLUE}Creating New Presentation${NC}"
echo "================================"

# Get presentation name
if [ -z "$1" ]; then
    read -p "Enter presentation name (e.g., 'ods-demo'): " PRES_NAME
else
    PRES_NAME=$1
fi

if [ -z "$PRES_NAME" ]; then
    echo "Error: Presentation name required"
    exit 1
fi

# Get presentation directory
PRES_DIR="presentation-app/${PRES_NAME}"
TEMPLATE_DIR="presentation-app/presentation-app-main"

# Check if template exists
if [ ! -d "$TEMPLATE_DIR" ]; then
    echo "Error: Template directory not found: $TEMPLATE_DIR"
    exit 1
fi

# Check if destination exists
if [ -d "$PRES_DIR" ]; then
    echo -e "${YELLOW}Warning: Directory $PRES_DIR already exists${NC}"
    read -p "Overwrite? (y/N): " OVERWRITE
    if [ "$OVERWRITE" != "y" ] && [ "$OVERWRITE" != "Y" ]; then
        echo "Cancelled"
        exit 0
    fi
    rm -rf "$PRES_DIR"
fi

# Copy template
echo -e "${GREEN}Copying template...${NC}"
cp -r "$TEMPLATE_DIR" "$PRES_DIR"

# Update package.json
echo -e "${GREEN}Updating package.json...${NC}"
cd "$PRES_DIR"

# Use sed to update package name (works on macOS and Linux)
if [[ "$OSTYPE" == "darwin"* ]]; then
    # macOS
    sed -i '' "s/\"name\": \"elastic-presentation\"/\"name\": \"$PRES_NAME\"/" package.json
else
    # Linux
    sed -i "s/\"name\": \"elastic-presentation\"/\"name\": \"$PRES_NAME\"/" package.json
fi

# Install dependencies
echo -e "${GREEN}Installing dependencies...${NC}"
npm install

echo ""
echo -e "${GREEN}✅ Presentation created successfully!${NC}"
echo ""
echo "Next steps:"
echo "  1. cd $PRES_DIR"
echo "  2. npm run dev"
echo "  3. Edit scenes in src/scenes/"
echo ""
echo "Files to customize:"
echo "  - src/App.jsx (scene order)"
echo "  - src/scenes/*.jsx (scene content)"
echo "  - tailwind.config.js (colors/branding)"
echo ""
