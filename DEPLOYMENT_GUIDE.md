# UPI Lookup API - Deployment Guide

## 🚀 Production Ready API

This API is ready to deploy on any hosting platform.

## 📁 Files Included

- `production_api.py` - Main API file
- `requirements_production.txt` - Dependencies
- `DEPLOYMENT_GUIDE.md` - This guide

## 🌐 Deployment Options

### 1. **Heroku Deployment**

```bash
# Install Heroku CLI
# Create new app
heroku create your-api-name

# Set environment variables
heroku config:set DEBUG=False

# Deploy
git add .
git commit -m "Deploy UPI API"
git push heroku main
```

### 2. **Railway Deployment**

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and deploy
railway login
railway init
railway up
```

### 3. **Render Deployment**

1. Connect your GitHub repository
2. Select `production_api.py` as main file
3. Set build command: `pip install -r requirements_production.txt`
4. Set start command: `gunicorn production_api:app`

### 4. **DigitalOcean App Platform**

1. Create new app
2. Connect GitHub repository
3. Set main file: `production_api.py`
4. Deploy

### 5. **AWS EC2/Google Cloud/Azure**

```bash
# Install dependencies
pip install -r requirements_production.txt

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 production_api:app

# Or with Flask
python production_api.py
```

## 🔧 Environment Variables

```bash
PORT=5000          # Port number
DEBUG=False        # Debug mode
```

## 📊 API Endpoints

### **Main Endpoint**
```
GET /api/upi?upi_id=amanranjan2626@ybl&key=notfirnkanshs
```

### **Health Check**
```
GET /health
```

### **API Info**
```
GET /
```

### **Statistics**
```
GET /api/stats
```

## 🔑 API Keys

| Key | User Type |
|-----|-----------|
| `notfirnkanshs` | Free User |
| `456` | Premium User |
| `keyNever019191` | Admin |

## 🏦 Supported Banks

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

## 🌍 CORS Enabled

API supports CORS for all domains, so you can use it from any website.

## 📱 Usage Examples

### **JavaScript/Fetch**
```javascript
fetch('https://your-api-url.com/api/upi?upi_id=amanranjan2626@ybl&key=notfirnkanshs')
  .then(response => response.json())
  .then(data => console.log(data));
```

### **cURL**
```bash
curl -X GET "https://your-api-url.com/api/upi?upi_id=amanranjan2626@ybl&key=notfirnkanshs"
```

### **Python**
```python
import requests

response = requests.get(
    'https://your-api-url.com/api/upi',
    params={'upi_id': 'amanranjan2626@ybl', 'key': 'notfirnkanshs'}
)
print(response.json())
```

## 🔒 Security Features

- API key authentication
- CORS enabled
- Input validation
- Error handling
- No external API dependencies

## 📈 Performance

- Fast response times
- No external API calls
- Lightweight
- Scalable

## 🎯 Ready to Deploy!

Your API is production-ready and can be deployed on any platform!
