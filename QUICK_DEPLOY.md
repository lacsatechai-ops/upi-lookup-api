# UPI Lookup API - Quick Deployment Guide

## Your API is Ready for Deployment!

### Files Created:
- production_api.py (Main API)
- requirements_production.txt (Dependencies)
- Procfile (For Heroku)
- render.yaml (For Render)

## EASIEST DEPLOYMENT OPTIONS:

### 1. RAILWAY (Recommended - Free & Easy)
1. Go to https://railway.app
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select this repository
5. Railway will auto-detect Python and deploy!
6. Your API will be live in 2 minutes!

### 2. RENDER (Free & Easy)
1. Go to https://render.com
2. Sign up with GitHub
3. Click "New +" → "Web Service"
4. Connect GitHub repository
5. Select this repository
6. Configure:
   - Build Command: pip install -r requirements_production.txt
   - Start Command: gunicorn production_api:app
7. Click "Deploy"
8. Your API will be live!

### 3. HEROKU (Free Tier)
1. Install Heroku CLI
2. Run: heroku create your-api-name
3. Run: git push heroku main
4. Your API will be live!

## Your API will be available at:
https://your-domain.com/api/upi?upi_id=amanranjan2626@ybl&key=notfirnkanshs

## API Keys:
- notfirnkanshs (Free User)
- 456 (Premium User)
- keyNever019191 (Admin)

## Supported Banks:
- @ybl (Yes Bank)
- @paytm (Paytm Payments Bank)
- @okaxis (Axis Bank)
- @okhdfcbank (HDFC Bank)
- @okicici (ICICI Bank)
- @oksbi (SBI Bank)
- @okbob (Bank of Baroda)
- @okpnb (Punjab National Bank)
- @okkotak (Kotak Mahindra Bank)
- @okunion (Union Bank)

## Features:
- No External APIs
- CORS Enabled
- Production Ready
- Fast Response
- Secure Authentication

## Ready to Deploy!
Choose any platform above and follow the steps.
Your API is production-ready!
