# 🚀 API Deployment Instructions

## Option 1: Render (Recommended - Free)

### Steps:
1. Go to [render.com](https://render.com)
2. Sign up with GitHub
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Select this repository
6. Configure:
   - **Build Command:** `pip install -r requirements_production.txt`
   - **Start Command:** `gunicorn production_api:app`
   - **Python Version:** 3.11
7. Click "Deploy"

### Your API will be available at:
`https://your-app-name.onrender.com`

## Option 2: Railway

### Steps:
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Click "New Project" → "Deploy from GitHub repo"
4. Select this repository
5. Railway will auto-detect Python and deploy

### Your API will be available at:
`https://your-app-name.railway.app`

## Option 3: Heroku

### Steps:
1. Install Heroku CLI
2. Run these commands:
```bash
heroku create your-api-name
git add .
git commit -m "Deploy UPI API"
git push heroku main
```

### Your API will be available at:
`https://your-api-name.herokuapp.com`

## Option 4: DigitalOcean App Platform

### Steps:
1. Go to [DigitalOcean App Platform](https://cloud.digitalocean.com/apps)
2. Create new app
3. Connect GitHub repository
4. Select this repository
5. Configure:
   - **Source Directory:** `/`
   - **Build Command:** `pip install -r requirements_production.txt`
   - **Run Command:** `gunicorn production_api:app`
6. Deploy

## 🔧 After Deployment

### Test Your API:
```bash
curl "https://your-domain.com/api/upi?upi_id=amanranjan2626@ybl&key=notfirnkanshs"
```

### API Endpoints:
- `GET /api/upi` - Main UPI lookup
- `GET /health` - Health check
- `GET /api/stats` - API statistics
- `GET /` - API information

## 🎯 All Set!

Your API will be live and accessible from anywhere in the world!
