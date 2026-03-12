#!/usr/bin/env python
"""
Flask wrapper for Streamlit app on Vercel
Serves the Streamlit dashboard through HTTP
"""
import os
import subprocess
import sys
import threading
import time
from pathlib import Path
from flask import Flask, render_template_string

app = Flask(__name__)

# Store the streamlit process
streamlit_process = None
streamlit_started = False

def start_streamlit():
    """Start streamlit in a separate thread"""
    global streamlit_process, streamlit_started
    
    if not streamlit_started:
        try:
            streamlit_process = subprocess.Popen(
                [
                    sys.executable, "-m", "streamlit", "run",
                    "dashboard.py",
                    "--server.port=8501",
                    "--server.address=127.0.0.1",
                    "--server.headless=true",
                    "--client.showErrorDetails=false",
                    "--logger.level=error",
                    "--browser.serverAddress=localhost"
                ],
                cwd=str(Path(__file__).parent),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
            streamlit_started = True
            time.sleep(2)  # Give Streamlit time to start
        except Exception as e:
            print(f"Error starting Streamlit: {e}")

# Start Streamlit on app initialization
start_streamlit()

@app.route('/')
def index():
    """Serve Streamlit dashboard"""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>RiskGraph 2.0 - Loading...</title>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body { 
                margin: 0; 
                padding: 0;
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            .loader {
                text-align: center;
                color: white;
            }
            .spinner {
                border: 4px solid rgba(255,255,255,0.3);
                border-top: 4px solid white;
                border-radius: 50%;
                width: 40px;
                height: 40px;
                animation: spin 1s linear infinite;
                margin: 20px auto;
            }
            @keyframes spin {
                0% { transform: rotate(0deg); }
                100% { transform: rotate(360deg); }
            }
        </style>
    </head>
    <body>
        <div class="loader">
            <div class="spinner"></div>
            <h1>RiskGraph 2.0</h1>
            <p>Initializing dashboard...</p>
        </div>
        <script>
            // Redirect to Streamlit after a brief delay
            setTimeout(() => {
                window.location.href = 'http://localhost:8501/';
            }, 2000);
        </script>
    </body>
    </html>
    """
    return render_template_string(html)

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return {"status": "ok", "service": "RiskGraph 2.0"}, 200

@app.route('/api/info')
def info():
    """API info endpoint"""
    return {
        "name": "RiskGraph 2.0",
        "version": "2.0",
        "description": "Graph-Based Capital Flow Simulation for Portfolio Risk",
        "features": [
            "Live market data via yfinance",
            "Dynamic correlation graph visualization",
            "Monte Carlo distribution analysis",
            "Capital flow contagion animation",
            "GSVI & Spectral Risk Ratio"
        ]
    }, 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8000))
    app.run(debug=False, host='0.0.0.0', port=port, threaded=True)
