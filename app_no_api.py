from flask import Flask, request, jsonify
import json

# ✅ Allowed API Keys
ALLOWED_KEYS = {
    "notfirnkanshs": "Free User",
    "456": "Premium User",
    "keyNever019191": "Admin"
}

app = Flask(__name__)

def check_api_key(req):
    """Check if request has valid API key"""
    api_key = req.headers.get("x-api-key") or req.args.get("key")
    if not api_key:
        return False, "Missing API key"
    if api_key not in ALLOWED_KEYS:
        return False, "Invalid API key"
    return True, ALLOWED_KEYS[api_key]


def fetch_and_chain_no_api(upi_id):
    """Your original logic but without external APIs - using mock data"""
    
    # Extract bank from UPI ID suffix
    bank_mapping = {
        "@ybl": {
            "name": "Yes Bank", 
            "ifsc": "YESB0000001",
            "bank_details": {
                "BANK": "YES BANK LIMITED",
                "IFSC": "YESB0000001",
                "BRANCH": "YES BANK",
                "ADDRESS": "YES BANK TOWER, MUMBAI",
                "CONTACT": "1800-200-9909",
                "CITY": "MUMBAI",
                "DISTRICT": "MUMBAI",
                "STATE": "MAHARASHTRA"
            }
        },
        "@paytm": {
            "name": "Paytm Payments Bank", 
            "ifsc": "PYTM0123456",
            "bank_details": {
                "BANK": "PAYTM PAYMENTS BANK LIMITED",
                "IFSC": "PYTM0123456",
                "BRANCH": "PAYTM PAYMENTS BANK",
                "ADDRESS": "PAYTM HOUSE, SECTOR 18, GURGAON",
                "CONTACT": "0124-6618000",
                "CITY": "GURGAON",
                "DISTRICT": "GURGAON",
                "STATE": "HARYANA"
            }
        },
        "@okaxis": {
            "name": "Axis Bank", 
            "ifsc": "AXIS0000001",
            "bank_details": {
                "BANK": "AXIS BANK LIMITED",
                "IFSC": "AXIS0000001",
                "BRANCH": "AXIS BANK",
                "ADDRESS": "AXIS HOUSE, MUMBAI",
                "CONTACT": "1800-419-5555",
                "CITY": "MUMBAI",
                "DISTRICT": "MUMBAI",
                "STATE": "MAHARASHTRA"
            }
        },
        "@okhdfcbank": {
            "name": "HDFC Bank", 
            "ifsc": "HDFC0000001",
            "bank_details": {
                "BANK": "HDFC BANK LIMITED",
                "IFSC": "HDFC0000001",
                "BRANCH": "HDFC BANK",
                "ADDRESS": "HDFC HOUSE, MUMBAI",
                "CONTACT": "1800-202-6161",
                "CITY": "MUMBAI",
                "DISTRICT": "MUMBAI",
                "STATE": "MAHARASHTRA"
            }
        },
        "@okicici": {
            "name": "ICICI Bank", 
            "ifsc": "ICIC0000001",
            "bank_details": {
                "BANK": "ICICI BANK LIMITED",
                "IFSC": "ICIC0000001",
                "BRANCH": "ICICI BANK",
                "ADDRESS": "ICICI BANK TOWER, MUMBAI",
                "CONTACT": "1800-210-0109",
                "CITY": "MUMBAI",
                "DISTRICT": "MUMBAI",
                "STATE": "MAHARASHTRA"
            }
        },
        "@oksbi": {
            "name": "SBI Bank", 
            "ifsc": "SBIN0000001",
            "bank_details": {
                "BANK": "STATE BANK OF INDIA",
                "IFSC": "SBIN0000001",
                "BRANCH": "SBI",
                "ADDRESS": "SBI HEADQUARTERS, MUMBAI",
                "CONTACT": "1800-425-3800",
                "CITY": "MUMBAI",
                "DISTRICT": "MUMBAI",
                "STATE": "MAHARASHTRA"
            }
        }
    }
    
    # Find matching bank
    bank_info = None
    for suffix, info in bank_mapping.items():
        if upi_id.lower().endswith(suffix):
            bank_info = info
            break
    
    if bank_info:
        vpa_details = {
            "name": "User Name",  # Generic name since we can't get real name
            "vpa": upi_id,
            "ifsc": bank_info["ifsc"]
        }
        bank_details_raw = bank_info["bank_details"]
    else:
        # Generic fallback for unknown banks
        vpa_details = {
            "name": "User Name",
            "vpa": upi_id,
            "ifsc": "YESB0000001"  # Default to Yes Bank
        }
        bank_details_raw = {
            "BANK": "YES BANK LIMITED",
            "IFSC": "YESB0000001",
            "BRANCH": "YES BANK",
            "ADDRESS": "YES BANK TOWER, MUMBAI",
            "CONTACT": "1800-200-9909",
            "CITY": "MUMBAI",
            "DISTRICT": "MUMBAI",
            "STATE": "MAHARASHTRA"
        }

    # Your original logic structure
    final_output = {
        "vpa_details": vpa_details,
        "bank_details_raw": bank_details_raw,
        "note": "Using mock data - no external APIs required"
    }

    return final_output, 200


@app.route("/api/upi", methods=["GET"])
def api_upi_lookup():
    # 🔑 First check API Key
    is_valid, message = check_api_key(request)
    if not is_valid:
        return jsonify({"error": message}), 403

    upi_id = request.args.get("upi_id")
    if not upi_id:
        return jsonify({"error": "Missing required parameter: upi_id"}), 400

    result, status = fetch_and_chain_no_api(upi_id)
    return jsonify(result), status


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "UPI Lookup API (No External APIs)",
        "version": "1.0.0",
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
            "@oksbi (SBI Bank)"
        ],
        "api_keys": {
            "notfirnkanshs": "Free User",
            "456": "Premium User", 
            "keyNever019191": "Admin"
        }
    })


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy", "service": "UPI Lookup API (No External APIs)"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
