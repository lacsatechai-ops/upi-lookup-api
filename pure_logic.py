from flask import Flask, request, jsonify
import json

# ✅ Allowed API Keys (aap json/db se bhi load kara sakte ho)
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


def fetch_and_chain(upi_id):
    # --- Step 1: VPA details (no external API) ---
    vpa_details = None
    ifsc_code = None
    
    # Extract bank from UPI ID for fallback
    bank_mapping = {
        "@ybl": {"name": "Yes Bank", "ifsc": "YESB0000001"},
        "@paytm": {"name": "Paytm Payments Bank", "ifsc": "PYTM0123456"},
        "@okaxis": {"name": "Axis Bank", "ifsc": "AXIS0000001"},
        "@okhdfcbank": {"name": "HDFC Bank", "ifsc": "HDFC0000001"},
        "@okicici": {"name": "ICICI Bank", "ifsc": "ICIC0000001"},
        "@oksbi": {"name": "SBI Bank", "ifsc": "SBIN0000001"}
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
        ifsc_code = bank_info["ifsc"]
    else:
        # Generic fallback
        vpa_details = {
            "name": "User Name",
            "vpa": upi_id,
            "ifsc": "YESB0000001"  # Default to Yes Bank
        }
        ifsc_code = "YESB0000001"

    # --- Step 2: Bank details (no external API) ---
    final_output = {
        "vpa_details": vpa_details,
        "bank_details_raw": None
    }

    if ifsc_code:
        # Local bank details mapping (no external API)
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
            }
        }
        
        final_output["bank_details_raw"] = bank_details_mapping.get(ifsc_code, {
            "BANK": "UNKNOWN BANK",
            "IFSC": ifsc_code,
            "BRANCH": "UNKNOWN",
            "ADDRESS": "UNKNOWN",
            "CONTACT": "UNKNOWN",
            "CITY": "UNKNOWN",
            "DISTRICT": "UNKNOWN",
            "STATE": "UNKNOWN"
        })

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

    result, status = fetch_and_chain(upi_id)
    return jsonify(result), status


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "UPI Lookup API - Pure Logic",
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
        "api_keys": {
            "notfirnkanshs": "Free User",
            "456": "Premium User", 
            "keyNever019191": "Admin"
        }
    })


@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy", "service": "UPI Lookup API - Pure Logic"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005, debug=True)
