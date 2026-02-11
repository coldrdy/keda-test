# Keda-Tech Backend Technical Test

Standalone microservice that generates professional PDF invoices for Guide Booker bookings. Built with FastAPI, deployed as an AWS Lambda container.

## Tech Stack

- **Language:** Python 3.9+
- **Framework:** FastAPI
- **PDF Engine:** fpdf2
- **Serverless:** Mangum (AWS Lambda adapter)
- **Container:** Docker (AWS Lambda base image)

## How It Works

```
Client → AWS Lambda → Mangum → FastAPI → PDF Engine → Client
```

1. Client sends `POST /generate-invoice` with booking data (JSON)
2. **AWS Lambda** receives the event and passes it to the container
3. **Mangum** translates the Lambda event into an ASGI request
4. **FastAPI** validates the input using Pydantic models
5. **fpdf2** generates a professional PDF invoice with headers, booking details, and totals
6. The PDF binary stream is returned to the client

For local development, uvicorn replaces Lambda + Mangum, serving the FastAPI app directly.

## Setup

### Local Development

```bash
# create virtual environment
uv venv .venv
source .venv/bin/activate

# install dependencies
uv pip install -r requirements.txt

# run dev server
uvicorn app.main:app --reload --port 8000
```

### Docker

The `docker-compose.yml` provides two modes:

| Service | Port | Description |
|---------|------|-------------|
| `api` | 8000 | Direct HTTP via uvicorn (easy testing) |
| `lambda` | 9000 | AWS Lambda RIE (production-like) |

```bash
# direct HTTP mode (recommended for testing)
docker compose up api

# Lambda RIE mode (production-like)
docker compose up lambda

# both
docker compose up
```

## Usage

### HTTP Mode

Works with `uvicorn` (local dev) or `docker compose up api` — standard HTTP requests.

Generate invoice:

```bash
curl -X POST http://localhost:8000/generate-invoice \
  -H "Content-Type: application/json" \
  -d '{
    "customer_name": "John Doe",
    "guide_name": "Bali Explorer",
    "date": "2026-04-05",
    "price": 150.00,
    "currency": "USD"
  }' \
  --output invoice.pdf
```

Health check:

```bash
curl http://localhost:8000/health
# {"status": "healthy"}
```

### Lambda Mode

Works with `docker compose up lambda` — simulates AWS Lambda Runtime Interface Emulator (RIE).

Requests must use the Lambda invocation endpoint with API Gateway v2 event format:

```bash
curl -s -X POST http://localhost:9000/2015-03-31/functions/function/invocations \
  -H "Content-Type: application/json" \
  -d '{
    "version": "2.0",
    "requestContext": {
      "http": {
        "method": "POST",
        "path": "/generate-invoice",
        "sourceIp": "127.0.0.1",
        "protocol": "HTTP/1.1",
        "userAgent": "curl"
      },
      "requestId": "test-123",
      "accountId": "123456789",
      "apiId": "test",
      "stage": "$default",
      "domainName": "localhost",
      "domainPrefix": "localhost",
      "time": "11/Feb/2026:00:00:00 +0000",
      "timeEpoch": 1770700800
    },
    "headers": {"content-type": "application/json"},
    "body": "{\"customer_name\":\"John Doe\",\"guide_name\":\"Bali Explorer\",\"date\":\"2026-04-05\",\"price\":150.00,\"currency\":\"USD\"}",
    "isBase64Encoded": false,
    "rawPath": "/generate-invoice",
    "rawQueryString": ""
  }'
```

The response body is base64-encoded. To decode and save as PDF:

```bash
curl -s -X POST http://localhost:9000/2015-03-31/functions/function/invocations \
  -H "Content-Type: application/json" \
  -d '{ ... }' \
  | python3 -c "import sys,json,base64; d=json.load(sys.stdin); open('invoice.pdf','wb').write(base64.b64decode(d['body']))"
```

### Request Body

| Field | Type | Rules |
|-------|------|-------|
| `customer_name` | string | required, min 1 char |
| `guide_name` | string | required, min 1 char |
| `date` | string | required, ISO 8601 (YYYY-MM-DD) |
| `price` | float | required, > 0 |
| `currency` | string | required, 3 chars (ISO 4217) |

### Response Codes

- `200` — PDF binary stream (`application/pdf`)
- `422` — validation error (invalid input)

## Testing

```bash
# run all tests
pytest tests/ -v

# run specific test file
pytest tests/test_models.py -v
pytest tests/test_pdf_generator.py -v
pytest tests/test_api.py -v
```

## API Docs

FastAPI auto-generates interactive API documentation (HTTP mode only):

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc
