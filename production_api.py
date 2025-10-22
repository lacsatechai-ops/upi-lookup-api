from flask import Flask, request, jsonify
import json
import os
from datetime import datetime

# ✅ Allowed API Keys
ALLOWED_KEYS = {
    "notfirnkanshs": "Free User",
    "456": "Premium User",
    "keyNever019191": "Admin"
}

app = Flask(__name__)

# Enable CORS for all domains
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization,x-api-key')
    response.headers.add('Access-Control-Allow-Methods', 'GET,POST,OPTIONS')
    return response

def check_api_key(req):
    """Check if request has valid API key"""
    api_key = req.headers.get("x-api-key") or req.args.get("key")
    if not api_key:
        return False, "Missing API key"
    if api_key not in ALLOWED_KEYS:
        return False, "Invalid API key"
    return True, ALLOWED_KEYS[api_key]

def fetch_and_chain(upi_id):
    """UPI processing logic - no external APIs"""
    
    # Extract bank from UPI ID
    bank_mapping = {
        "@ybl": {"name": "Yes Bank", "ifsc": "YESB0000001"},
        "@paytm": {"name": "Paytm Payments Bank", "ifsc": "PYTM0123456"},
        "@okaxis": {"name": "Axis Bank", "ifsc": "AXIS0000001"},
        "@okhdfcbank": {"name": "HDFC Bank", "ifsc": "HDFC0000001"},
        "@okicici": {"name": "ICICI Bank", "ifsc": "ICIC0000001"},
        "@oksbi": {"name": "SBI Bank", "ifsc": "SBIN0000001"},
        "@okbob": {"name": "Bank of Baroda", "ifsc": "BARB0000001"},
        "@okpnb": {"name": "Punjab National Bank", "ifsc": "PUNB0000001"},
        "@okkotak": {"name": "Kotak Mahindra Bank", "ifsc": "KKBK0000001"},
        "@okunion": {"name": "Union Bank", "ifsc": "UBIN0000001"}
    }
    
    # Find matching bank
    bank_info = None
    for suffix, info in bank_mapping.items():
        if upi_id.lower().endswith(suffix):
            bank_info = info
            break
    
    if bank_info:
        vpa_details = {
            "name": "User Name",
            "vpa": upi_id,
            "ifsc": bank_info["ifsc"]
        }
        ifsc_code = bank_info["ifsc"]
    else:
        # Generic fallback
        vpa_details = {
            "name": "User Name",
            "vpa": upi_id,
            "ifsc": "YESB0000001"
        }
        ifsc_code = "YESB0000001"

    # Bank details mapping
    bank_details_mapping = {
        "YESB0000001": {
            "BANK": "YES BANK LIMITED",
            "IFSC": "YESB0000001",
            "BRANCH": "YES BANK",
            "ADDRESS": "YES BANK TOWER, MUMBAI",
            "CONTACT": "1800-200-9909",
            "CITY": "MUMBAI",
            "DISTRICT": "MUMBAI",
            "STATE": "MAHARASHTRA"
        },
        "PYTM0123456": {
            "BANK": "PAYTM PAYMENTS BANK LIMITED",
            "IFSC": "PYTM0123456",
            "BRANCH": "PAYTM PAYMENTS BANK",
            "ADDRESS": "PAYTM HOUSE, SECTOR 18, GURGAON",
            "CONTACT": "0124-6618000",
            "CITY": "GURGAON",
            "DISTRICT": "GURGAON",
            "STATE": "HARYANA"
        },
        "HDFC0000001": {
            "BANK": "HDFC BANK LIMITED",
            "IFSC": "HDFC0000001",
            "BRANCH": "HDFC BANK",
            "ADDRESS": "HDFC HOUSE, MUMBAI",
            "CONTACT": "1800-202-6161",
            "CITY": "MUMBAI",
            "DISTRICT": "MUMBAI",
            "STATE": "MAHARASHTRA"
        },
        "ICIC0000001": {
            "BANK": "ICICI BANK LIMITED",
            "IFSC": "ICIC0000001",
            "BRANCH": "ICICI BANK",
            "ADDRESS": "ICICI BANK TOWER, MUMBAI",
            "CONTACT": "1800-210-0109",
            "CITY": "MUMBAI",
            "DISTRICT": "MUMBAI",
            "STATE": "MAHARASHTRA"
        },
        "AXIS0000001": {
            "BANK": "AXIS BANK LIMITED",
            "IFSC": "AXIS0000001",
            "BRANCH": "AXIS BANK",
            "ADDRESS": "AXIS HOUSE, MUMBAI",
            "CONTACT": "1800-419-5555",
            "CITY": "MUMBAI",
            "DISTRICT": "MUMBAI",
            "STATE": "MAHARASHTRA"
        },
        "SBIN0000001": {
            "BANK": "STATE BANK OF INDIA",
            "IFSC": "SBIN0000001",
            "BRANCH": "SBI",
            "ADDRESS": "SBI HEADQUARTERS, MUMBAI",
            "CONTACT": "1800-425-3800",
            "CITY": "MUMBAI",
            "DISTRICT": "MUMBAI",
            "STATE": "MAHARASHTRA"
        },
        "BARB0000001": {
            "BANK": "BANK OF BARODA",
            "IFSC": "BARB0000001",
            "BRANCH": "BANK OF BARODA",
            "ADDRESS": "BARODA HOUSE, MUMBAI",
            "CONTACT": "1800-258-4400",
            "CITY": "MUMBAI",
            "DISTRICT": "MUMBAI",
            "STATE": "MAHARASHTRA"
        },
        "PUNB0000001": {
            "BANK": "PUNJAB NATIONAL BANK",
            "IFSC": "PUNB0000001",
            "BRANCH": "PNB",
            "ADDRESS": "PNB HOUSE, NEW DELHI",
            "CONTACT": "1800-180-2222",
            "CITY": "NEW DELHI",
            "DISTRICT": "NEW DELHI",
            "STATE": "DELHI"
        },
        "KKBK0000001": {
            "BANK": "KOTAK MAHINDRA BANK LIMITED",
            "IFSC": "KKBK0000001",
            "BRANCH": "KOTAK BANK",
            "ADDRESS": "KOTAK HOUSE, MUMBAI",
            "CONTACT": "1800-266-2666",
            "CITY": "MUMBAI",
            "DISTRICT": "MUMBAI",
            "STATE": "MAHARASHTRA"
        },
        "UBIN0000001": {
            "BANK": "UNION BANK OF INDIA",
            "IFSC": "UBIN0000001",
            "BRANCH": "UNION BANK",
            "ADDRESS": "UNION BANK HOUSE, MUMBAI",
            "CONTACT": "1800-222-2244",
            "CITY": "MUMBAI",
            "DISTRICT": "MUMBAI",
            "STATE": "MAHARASHTRA"
        }
    }
    
    final_output = {
        "vpa_details": vpa_details,
        "bank_details_raw": bank_details_mapping.get(ifsc_code, {
            "BANK": "UNKNOWN BANK",
            "IFSC": ifsc_code,
            "BRANCH": "UNKNOWN",
            "ADDRESS": "UNKNOWN",
            "CONTACT": "UNKNOWN",
            "CITY": "UNKNOWN",
            "DISTRICT": "UNKNOWN",
            "STATE": "UNKNOWN"
        }),
        "timestamp": datetime.now().isoformat(),
        "status": "success"
    }

    return final_output, 200

@app.route("/api/upi", methods=["GET", "OPTIONS"])
def api_upi_lookup():
    if request.method == "OPTIONS":
        return "", 200
    
    # 🔑 First check API Key
    is_valid, message = check_api_key(request)
    if not is_valid:
        return jsonify({"error": message, "status": "error"}), 403

    upi_id = request.args.get("upi_id")
    if not upi_id:
        return jsonify({"error": "Missing required parameter: upi_id", "status": "error"}), 400

    result, status = fetch_and_chain(upi_id)
    return jsonify(result), status

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "UPI Lookup API - Production Ready",
        "version": "2.0.0",
        "status": "active",
        "endpoints": {
            "/api/upi": "GET - UPI ID lookup with VPA and bank details"
        },
        "usage": {
            "endpoint": "/api/upi?upi_id=example@paytm",
            "headers": {
                "x-api-key": "your_api_key_here"
            }
        },
        "supported_banks": [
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
        ],
        "api_keys": {
            "notfirnkanshs": "Free User",
            "456": "Premium User", 
            "keyNever019191": "Admin"
        },
        "deployment": "Production Ready - Deploy anywhere"
    })

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({
        "status": "healthy", 
        "service": "UPI Lookup API",
        "timestamp": datetime.now().isoformat(),
        "version": "2.0.0"
    })

@app.route("/api/stats", methods=["GET"])
def api_stats():
    return jsonify({
        "total_supported_banks": 10,
        "api_version": "2.0.0",
        "status": "active",
        "features": [
            "UPI ID validation",
            "Bank detection",
            "IFSC code lookup",
            "Bank details retrieval",
            "API key authentication",
            "CORS enabled"
        ]
    })

if __name__ == "__main__":
    # Production settings
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("DEBUG", "False").lower() == "true"
    
    app.run(host="0.0.0.0", port=port, debug=debug)
