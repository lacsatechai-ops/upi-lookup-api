import json

# ✅ Allowed API Keys
ALLOWED_KEYS = {
    "notfirnkanshs": "Free User",
    "456": "Premium User",
    "keyNever019191": "Admin"
}

def check_api_key(api_key):
    """Check if API key is valid"""
    if not api_key:
        return False, "Missing API key"
    if api_key not in ALLOWED_KEYS:
        return False, "Invalid API key"
    return True, ALLOWED_KEYS[api_key]

def fetch_and_chain(upi_id):
    """Your original logic - pure Python, no APIs"""
    
    # Extract bank from UPI ID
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
        })
    }

    return final_output

def main():
    """Main function to test your logic"""
    print("=== UPI Lookup Logic Test ===")
    print("Available API Keys:", list(ALLOWED_KEYS.keys()))
    print()
    
    # Test cases
    test_cases = [
        {"upi_id": "amanranjan2626@ybl", "api_key": "notfirnkanshs"},
        {"upi_id": "test@paytm", "api_key": "456"},
        {"upi_id": "john@okhdfcbank", "api_key": "keyNever019191"},
        {"upi_id": "priya@okicici", "api_key": "notfirnkanshs"}
    ]
    
    for i, test in enumerate(test_cases, 1):
        print(f"Test {i}: {test['upi_id']}")
        
        # Check API key
        is_valid, message = check_api_key(test['api_key'])
        if not is_valid:
            print(f"Error: {message}")
            continue
        
        # Process UPI ID
        result = fetch_and_chain(test['upi_id'])
        
        print(f"API Key: {message}")
        print(f"VPA Details: {result['vpa_details']}")
        print(f"Bank: {result['bank_details_raw']['BANK']}")
        print(f"IFSC: {result['bank_details_raw']['IFSC']}")
        print("-" * 50)

if __name__ == "__main__":
    main()
