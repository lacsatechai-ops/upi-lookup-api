#!/usr/bin/env python3
"""
Automatic Deployment Script for UPI Lookup API
This script will help you deploy your API automatically
"""

import os
import subprocess
import sys

def run_command(command):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        return result.returncode == 0, result.stdout, result.stderr
    except Exception as e:
        return False, "", str(e)

def main():
    print("🚀 UPI Lookup API - Automatic Deployment")
    print("=" * 50)
    
    print("\n📁 Files ready for deployment:")
    files = [
        "production_api.py",
        "requirements_production.txt", 
        "Procfile",
        "render.yaml",
        "deploy_instructions.md"
    ]
    
    for file in files:
        if os.path.exists(file):
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - Missing")
    
    print("\n🌐 Deployment Options:")
    print("1. Railway (Recommended - Free)")
    print("2. Render (Free)")
    print("3. Heroku (Free tier)")
    print("4. DigitalOcean (Paid)")
    
    print("\n📋 Quick Deployment Steps:")
    print("\n🔹 For Railway:")
    print("   1. Go to https://railway.app")
    print("   2. Sign up with GitHub")
    print("   3. Click 'New Project' → 'Deploy from GitHub repo'")
    print("   4. Select this repository")
    print("   5. Railway will auto-detect and deploy!")
    
    print("\n🔹 For Render:")
    print("   1. Go to https://render.com")
    print("   2. Sign up with GitHub")
    print("   3. Click 'New +' → 'Web Service'")
    print("   4. Connect GitHub repository")
    print("   5. Select this repository")
    print("   6. Configure:")
    print("      - Build Command: pip install -r requirements_production.txt")
    print("      - Start Command: gunicorn production_api:app")
    print("   7. Click 'Deploy'")
    
    print("\n🔹 For Heroku:")
    print("   1. Install Heroku CLI")
    print("   2. Run: heroku create your-api-name")
    print("   3. Run: git push heroku main")
    
    print("\n✅ Your API will be available at:")
    print("   https://your-domain.com/api/upi?upi_id=amanranjan2626@ybl&key=notfirnkanshs")
    
    print("\n🔑 API Keys:")
    print("   notfirnkanshs - Free User")
    print("   456 - Premium User")
    print("   keyNever019191 - Admin")
    
    print("\n🏦 Supported Banks:")
    banks = [
        "@ybl (Yes Bank)",
        "@paytm (Paytm Payments Bank)",
        "@okaxis (Axis Bank)",
        "@okhdfcbank (HDFC Bank)",
        "@okicici (ICICI Bank)",
        "@oksbi (SBI Bank)",
        "@okbob (Bank of Baroda)",
        "@okpnb (Punjab National Bank)",
        "@okkotak (Kotak Mahindra Bank)",
        "@okunion (Union Bank)"
    ]
    
    for bank in banks:
        print(f"   {bank}")
    
    print("\n🎯 Ready to Deploy!")
    print("Choose any platform above and follow the steps.")
    print("Your API is production-ready!")

if __name__ == "__main__":
    main()
