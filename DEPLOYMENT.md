# Vercel Deployment Instructions for RiskGraph 2.0

## Overview
RiskGraph 2.0 is now configured for deployment on Vercel. However, **Streamlit applications have limitations on Vercel** due to their WebSocket requirements and stateful nature.

## Recommended Deployment Options (in order of preference):

### ✅ Option 1: Streamlit Cloud (RECOMMENDED)
**Best for:** Full Streamlit functionality, easiest setup

1. Push your code to GitHub
2. Visit https://streamlit.io/cloud
3. Click "New app"
4. Connect your GitHub repository
5. Select `dashboard.py` as the main file
6. Deploy

**Advantages:**
- Full Streamlit support
- Free tier available
- Auto-deploys on GitHub push
- Best performance

### ✅ Option 2: Vercel with Landing Page (Current Setup)
**Best for:** Showcasing the project with info page

The current configuration deploys a landing page on Vercel that directs users to deploy on Streamlit Cloud. This is working but limited.

**To deploy:**
```bash
vercel
```

### ✅ Option 3: Railway or Render
**Best for:** Full app functionality on a traditional platform

1. Push to GitHub
2. Connect to Railway.app or Render.com
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `streamlit run dashboard.py`

## Issues Resolved:

### ✅ Fixed Configuration Issues:
1. **Added vercel.json** - Proper Vercel build configuration
2. **Added .streamlit/config.toml** - Streamlit server settings optimized for production
3. **Added requirements.txt updates** - Flask, gunicorn, and waitress for WSGI support
4. **Added wsgi.py** - WSGI application entry point for Vercel
5. **Added .gitignore** - Proper Git configuration excluding unnecessary files
6. **Added Procfile** - For alternative platform deployments

### ⚠️ Known Limits on Vercel:
- Vercel's serverless functions have:
  - 30-60 second execution timeout
  - Stateless architecture
  - Limited memory (up to 3008MB)
  
- Streamlit requires:
  - WebSocket connections (persistent)
  - Longer execution times
  - Stateful session management

## Environment Variables

If needed, create a `.env` file with:
```
STREAMLIT_SERVER_HEADLESS=true
STREAMLIT_CLIENT_SHOWSTDERR=false
```

## Testing Locally

```bash
# Run Streamlit directly
streamlit run dashboard.py

# Or test WSGI app
python wsgi.py

# Or use gunicorn
gunicorn wsgi:application --bind 0.0.0.0:8000
```

## Troubleshooting

### If you see deployment errors:

1. **Missing dependencies** - Ensure all packages in `requirements.txt` are specified
2. **Python version mismatch** - Vercel uses Python 3.10 (set in vercel.json)
3. **Build timeout** - Some packages take time to build; consider using pre-built wheels
4. **Runtime timeout** - Vercel functions timeout after 60 seconds; use Streamlit Cloud instead

## Final Recommendation

**For best results with Streamlit:**
- Use **Streamlit Cloud** (Official Streamlit hosting)
- Fallback: **Railway.app** or **Render.com**
- Vercel: Good for static sites and APIs, not ideal for stateful Streamlit apps

## Deploy to Streamlit Cloud

```bash
# 1. Ensure code is on GitHub
git push origin main

# 2. Go to https://streamlit.io/cloud
# 3. Click "New app" and connect your repo
# 4. Select "dashboard.py" as the main file
```

---

Created: March 2026
Last Updated: March 12, 2026
