# UPI Lookup API

A Flask-based API service that provides UPI ID verification and bank details lookup using FamPay and Razorpay APIs.

## Features

- 🔍 UPI ID verification and VPA details lookup
- 🏦 Bank details retrieval using IFSC codes
- 🔐 API key-based authentication
- 📊 Comprehensive response with VPA and bank information
- ⚡ Fast and reliable service

## Installation

1. Clone or download this repository
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the API

Start the Flask application:

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### 1. Home/Info Endpoint

**GET** `/`

Returns API information and available endpoints.

**Response:**
```json
{
  "message": "UPI Lookup API",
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
}
```

### 2. UPI Lookup Endpoint

**GET** `/api/upi`

Lookup UPI ID details including VPA information and bank details.

**Parameters:**
- `upi_id` (required): The UPI ID to lookup (e.g., `example@paytm`)

**Headers:**
- `x-api-key` (required): Your API key for authentication

**Example Request:**
```bash
curl -X GET "http://localhost:5000/api/upi?upi_id=example@paytm" \
  -H "x-api-key: notfirnkanshs"
```

**Example Response:**
```json
{
  "vpa_details": {
    "name": "John Doe",
    "vpa": "example@paytm",
    "ifsc": "PYTM0123456"
  },
  "bank_details_raw": {
    "BANK": "PAYTM PAYMENTS BANK LIMITED",
    "IFSC": "PYTM0123456",
    "BRANCH": "PAYTM PAYMENTS BANK",
    "ADDRESS": "PAYTM HOUSE, SECTOR 18, GURGAON",
    "CONTACT": "0124-6618000",
    "CITY": "GURGAON",
    "DISTRICT": "GURGAON",
    "STATE": "HARYANA"
  }
}
```

### 3. Health Check Endpoint

**GET** `/health`

Check if the API service is running.

**Response:**
```json
{
  "status": "healthy",
  "service": "UPI Lookup API"
}
```

## API Keys

The API uses key-based authentication. Available API keys:

| API Key | User Type |
|---------|-----------|
| `notfirnkanshs` | Free User |
| `456` | Premium User |
| `keyNever019191` | Admin |

## Error Responses

### Missing API Key
```json
{
  "error": "Missing API key"
}
```
**Status Code:** 403

### Invalid API Key
```json
{
  "error": "Invalid API key"
}
```
**Status Code:** 403

### Missing UPI ID
```json
{
  "error": "Missing required parameter: upi_id"
}
```
**Status Code:** 400

### API Service Error
```json
{
  "error": "FamPay API call failed: [error details]"
}
```
**Status Code:** 500

## How It Works

1. **VPA Verification**: The API first calls FamPay's VPA verification service to get basic UPI details
2. **Bank Details**: If an IFSC code is found, it fetches detailed bank information from Razorpay's IFSC API
3. **Response**: Returns combined VPA and bank details in a structured format

## Configuration

The API uses the following external services:
- **FamPay API**: `https://halfblood.famapp.in/vpa/verifyExt`
- **Razorpay IFSC API**: `https://ifsc.razorpay.com/`

## Development

To run in development mode with debug enabled:

```bash
python app.py
```

The API will run with debug mode enabled, showing detailed error messages and auto-reloading on code changes.

## Production Deployment

For production deployment:

1. Set `debug=False` in the `app.run()` call
2. Use a production WSGI server like Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## License

This project is for educational and development purposes.
