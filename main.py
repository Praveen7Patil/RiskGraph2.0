#!/usr/bin/env python
"""
RiskGraph 2.0 Main Entry Point for Vercel Deployment
Streamlit application entry point
"""

import os
import sys
import subprocess
from pathlib import Path

def run_streamlit():
    """Run Streamlit application"""
    app_path = Path(__file__).parent / "dashboard.py"
    
    # Configure Streamlit for production
    os.environ["STREAMLIT_SERVER_HEADLESS"] = "true"
    os.environ["STREAMLIT_SERVER_PORT"] = os.environ.get("PORT", "8501")
    os.environ["STREAMLIT_SERVER_ADDRESS"] = "0.0.0.0"
    os.environ["STREAMLIT_CLIENT_SHOWSTDERR"] = "false"
    os.environ["STREAMLIT_LOGGER_LEVEL"] = "error"
    
    # Run streamlit
    subprocess.run(
        [sys.executable, "-m", "streamlit", "run", str(app_path)],
        cwd=Path(__file__).parent
    )

if __name__ == "__main__":
    run_streamlit()
