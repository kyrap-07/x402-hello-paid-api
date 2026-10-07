import httpx
import base64
import json

BASE_URL = "http://localhost:8000"


def main():
    print("calling /weather without payment...")
    r = httpx.get(f"{BASE_URL}/weather", timeout=10)
    print("status:", r.status_code)

    if r.status_code != 402:
        print("expected 402, got something else")
        print(r.text)
        return

    # x402 sends payment requirements in a header (base64 json)
    payment_required = r.headers.get("payment-required")
    if not payment_required:
        print("no PAYMENT-REQUIRED header found")
        print("headers:", dict(r.headers))
        return

    decoded = json.loads(base64.b64decode(payment_required).decode())
    print("\npayment required details:")
    print(json.dumps(decoded, indent=2))

    option = decoded["accepts"][0]
    print("\nwhat i would need to pay:")
    print(f"- network: {option['network']}")
    print(f"- amount (raw): {option['maxAmountRequired']}")
    print(f"- asset: {option['asset']}")
    print(f"- pay to: {option['payTo']}")

    print("\nnext step (not implemented here): sign payment and retry with PAYMENT-SIGNATURE header")


if __name__ == "__main__":
    main()
