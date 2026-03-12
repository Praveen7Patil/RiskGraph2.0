"""
Flask wrapper for Streamlit app on Vercel
"""
from flask import Flask, send_file, render_template_string
import subprocess
import sys
import os
from pathlib import Path
import threading

app = Flask(__name__)

# Store the streamlit process
streamlit_process = None

def start_streamlit():
    """Start streamlit in a separate process"""
    global streamlit_process
    
    if streamlit_process is None:
        try:
            streamlit_process = subprocess.Popen(
                [
                    sys.executable, "-m", "streamlit", "run",
                    "dashboard.py",
                    "--server.port=8501",
                    "--server.address=localhost",
                    "--server.headless=true",
                    "--client.showErrorDetails=false",
                    "--logger.level=error"
                ],
                cwd=os.path.dirname(os.path.abspath(__file__)),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except Exception as e:
            print(f"Error starting Streamlit: {e}")

@app.route('/')
def index():
    """Proxy to Streamlit app"""
    start_streamlit()
    
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>RiskGraph 2.0</title>
        <script>
            window.location.href = 'http://localhost:8501/';
        </script>
    </head>
    <body>
        <p>Redirecting to RiskGraph Dashboard...</p>
    </body>
    </html>
    """
    return render_template_string(html)

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return {"status": "ok"}, 200

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=3000)
