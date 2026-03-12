@echo off
REM Vercel Deployment Script for Windows
REM This script helps set up RiskGraph on Vercel

echo.
echo =====================================
echo RiskGraph 2.0 - Vercel Deployment Setup
echo =====================================
echo.

REM Check if vercel CLI is installed
where vercel >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Error: Vercel CLI not found
    echo Install it with: npm install -g vercel
    echo.
    pause
    exit /b 1
)

echo [OK] Vercel CLI found
echo.

REM Check if Git is initialized
if not exist .git (
    echo Warning: Not a Git repository
    echo Initializing Git...
    git init
    git add .
    git commit -m "Initial commit"
)

echo.
echo Deploying to Vercel...
echo.

REM Run Vercel deployment
call vercel

echo.
echo Deployment complete!
echo.
echo NOTE: For full Streamlit functionality, consider:
echo   1. Streamlit Cloud (https://streamlit.io/cloud) - RECOMMENDED
echo   2. Railway.app or Render.com for traditional hosting
echo.
pause
