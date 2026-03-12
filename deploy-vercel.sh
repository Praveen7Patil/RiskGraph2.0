#!/bin/bash

# Vercel Initialization Script
# This script helps set up RiskGraph on Vercel

echo "🚀 RiskGraph 2.0 - Vercel Deployment Setup"
echo "=========================================="
echo ""

# Check if vercel CLI is installed
if ! command -v vercel &> /dev/null; then
    echo "❌ Vercel CLI not found"
    echo "Install it with: npm install -g vercel"
    exit 1
fi

echo "✅ Vercel CLI found"
echo ""

# Check if Git is initialized
if [ ! -d .git ]; then
    echo "⚠️  Not a Git repository"
    echo "Initializing Git..."
    git init
    git add .
    git commit -m "Initial commit"
fi

echo ""
echo "🔗 Deploying to Vercel..."
echo ""

# Run Vercel deployment
vercel

echo ""
echo "✅ Deployment complete!"
echo ""
echo "📌 NOTE: For full Streamlit functionality, consider:"
echo "   1. Streamlit Cloud (https://streamlit.io/cloud) - RECOMMENDED"
echo "   2. Railway.app or Render.com for traditional hosting"
echo ""
