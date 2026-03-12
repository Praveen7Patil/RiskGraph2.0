"""
Production WSGI application for Vercel deployment
Runs the Streamlit dashboard in a way compatible with Vercel
"""
import os
import sys
from pathlib import Path

# Add the project directory to the Python path
project_dir = Path(__file__).parent
sys.path.insert(0, str(project_dir))

def application(environ, start_response):
    """
    WSGI application entry point for Vercel
    Redirects to Streamlit Cloud or runs app locally
    """
    
    status = '200 OK'
    headers = [
        ('Content-Type', 'text/html; charset=utf-8'),
        ('Access-Control-Allow-Origin', '*'),
        ('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS'),
        ('Access-Control-Allow-Headers', 'Content-Type'),
    ]
    start_response(status, headers)
    
    html = b"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>RiskGraph 2.0 - Portfolio Risk Dashboard</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 20px;
            }
            .container {
                background: white;
                border-radius: 12px;
                padding: 40px;
                max-width: 600px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
                text-align: center;
            }
            h1 {
                color: #333;
                margin-bottom: 10px;
                font-size: 28px;
            }
            .subtitle {
                color: #666;
                margin-bottom: 30px;
                font-size: 14px;
            }
            .info-box {
                background: #f5f5f5;
                border-left: 4px solid #667eea;
                padding: 20px;
                margin: 20px 0;
                text-align: left;
                border-radius: 4px;
            }
            .info-box h3 {
                color: #333;
                margin-bottom: 10px;
                font-size: 16px;
            }
            .info-box p {
                color: #666;
                line-height: 1.6;
                font-size: 14px;
                margin: 8px 0;
            }
            .button {
                display: inline-block;
                padding: 12px 30px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                text-decoration: none;
                border-radius: 6px;
                margin: 10px;
                font-weight: 500;
                transition: transform 0.2s, box-shadow 0.2s;
            }
            .button:hover {
                transform: translateY(-2px);
                box-shadow: 0 10px 20px rgba(102, 126, 234, 0.4);
            }
            .button.secondary {
                background: #f0f0f0;
                color: #333;
                border: 2px solid #ddd;
            }
            .button.secondary:hover {
                box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            }
            .feature-list {
                text-align: left;
                color: #666;
                font-size: 14px;
                margin: 20px 0;
            }
            .feature-list li {
                margin: 8px 0;
                padding-left: 20px;
                position: relative;
            }
            .feature-list li:before {
                content: "✓";
                position: absolute;
                left: 0;
                color: #667eea;
                font-weight: bold;
            }
            .status {
                font-size: 12px;
                color: #999;
                margin-top: 20px;
                padding-top: 20px;
                border-top: 1px solid #eee;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>RiskGraph 2.0</h1>
            <p class="subtitle">Graph-Based Capital Flow Simulation for Portfolio Risk</p>
            
            <div class="info-box">
                <h3>🚀 Getting Started</h3>
                <p>To run RiskGraph locally:</p>
                <p><code style="background: #eee; padding: 4px 8px; border-radius: 3px;">streamlit run dashboard.py</code></p>
            </div>
            
            <div class="info-box">
                <h3>✨ Features</h3>
                <ul class="feature-list">
                    <li>Live market data via yfinance</li>
                    <li>Dynamic correlation graph visualization</li>
                    <li>Monte Carlo distribution analysis</li>
                    <li>Capital flow contagion animation</li>
                    <li>GSVI & Spectral Risk Ratio</li>
                </ul>
            </div>
            
            <div class="info-box">
                <h3>💡 Deployment Option</h3>
                <p>For the best Streamlit experience, consider deploying to:</p>
                <a href="https://streamlit.io/cloud" class="button" target="_blank">Streamlit Cloud</a>
            </div>
            
            <div class="info-box">
                <h3>📚 Learn More</h3>
                <p>Check out the documentation and code:</p>
                <a href="https://github.com/Praveen7Patil/RiskGraph2.0" class="button secondary" target="_blank">GitHub Repository</a>
            </div>
            
            <div class="status">
                <p>Status: Dashboard ready for deployment</p>
                <p>Last updated: March 2026</p>
            </div>
        </div>
    </body>
    </html>
    """
    
    return [html]

# For local development with Flask
if __name__ == '__main__':
    from waitress import serve
    serve(application, host='0.0.0.0', port=8000)
