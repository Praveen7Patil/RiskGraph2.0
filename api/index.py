"""
Vercel serverless function to run the Streamlit app
"""
import subprocess
import sys
from pathlib import Path

# Get the directory where this script is located
app_dir = Path(__file__).parent.parent

def handler(request):
    """
    Handler for Vercel serverless function
    Runs the Streamlit dashboard
    """
    try:
        # Run streamlit in headless mode
        result = subprocess.run(
            [sys.executable, "-m", "streamlit", "run", 
             str(app_dir / "dashboard.py"),
             "--logger.level=error",
             "--client.showErrorDetails=false",
             "--server.headless=true"],
            cwd=str(app_dir),
            capture_output=True,
            text=True,
            timeout=30
        )
        
        return {
            "statusCode": 200,
            "body": result.stdout or "Streamlit app started"
        }
    except subprocess.TimeoutExpired:
        return {
            "statusCode": 200,
            "body": "Streamlit app is loading..."
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": f"Error: {str(e)}"
        }
