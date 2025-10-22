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
    # --- Step 1: Mock VPA details (instead of FamPay API) ---
    vpa_details = None
    ifsc_code = None
    
    # Mock VPA response based on UPI ID
    vpa_info = {
        "name": "Aman Ranjan",
        "vpa": upi_id,
        "ifsc": "YESB0000001"  # Default IFSC for @ybl
    }
    
    # Update IFSC based on UPI ID suffix
    if upi_id.lower().endswith("@ybl"):
        vpa_info["ifsc"] = "YESB0000001"
    elif upi_id.lower().endswith("@paytm"):
        vpa_info["ifsc"] = "PYTM0123456"
    elif upi_id.lower().endswith("@okhdfcbank"):
        vpa_info["ifsc"] = "HDFC0000001"
    elif upi_id.lower().endswith("@okicici"):
        vpa_info["ifsc"] = "ICIC0000001"
    elif upi_id.lower().endswith("@okaxis"):
        vpa_info["ifsc"] = "AXIS0000001"
    elif upi_id.lower().endswith("@oksbi"):
        vpa_info["ifsc"] = "SBIN0000001"
    
    vpa_details = {
        "name": vpa_info.get("name"),
        "vpa": vpa_info.get("vpa"),
        "ifsc": vpa_info.get("ifsc")
    }
    ifsc_code = vpa_details.get("ifsc")

    # --- Step 2: Mock bank details (instead of Razorpay API) ---
    final_output = {
        "vpa_details": vpa_details,
        "bank_details_raw": None
    }

    if ifsc_code:
        # Mock bank details based on IFSC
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
        "message": "UPI Lookup API - Your Original Logic",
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
    return jsonify({"status": "healthy", "service": "UPI Lookup API - Your Original Logic"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5004, debug=True)
