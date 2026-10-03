from fastapi import FastAPI, Response, Request
import json
import base64

app = FastAPI(title="x402 hello paid api")

# This is a toy example.
# Real x402 servers use the x402 middleware/facilitator.
# Here I just return a 402 response shape so I can understand the handshake.

PAYMENT_REQUIRED = {
    "x402Version": 1,
    "error": "Payment required",
    "accepts": [
        {
            "scheme": "exact",
            "network": "eip155:84532",  # Base Sepolia
            "maxAmountRequired": "10000",  # 0.01 USDC (6 decimals)
            "resource": "http://localhost:8000/weather",
            "description": "Weather report",
            "mimeType": "application/json",
            "payTo": "0x0000000000000000000000000000000000000000",
            "asset": "0x036CbD53842c5426634e7929541eC2318f3dCF7e"
        }
    ]
}


@app.get("/health")
def health():
    return {"ok": True}


@app.get("/weather")
def weather(request: Request):
    # If no payment header, ask for payment.
    payment_signature = request.headers.get("payment-signature")
    payment_header = request.headers.get("x-payment")  # old name I saw in examples

    if not payment_signature and not payment_header:
        body = {"message": "payment required for /weather"}
        encoded = base64.b64encode(json.dumps(PAYMENT_REQUIRED).encode()).decode()
        return Response(
            content=json.dumps(body),
            status_code=402,
            media_type="application/json",
            headers={"PAYMENT-REQUIRED": encoded},
        )

    # Fake "paid" path for learning.
    return {
        "city": "Kolkata",
        "forecast": "humid with evening rain",
        "unit": "C",
        "paid": True,
        "note": "this is a mock paid response"
    }
