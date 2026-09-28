# x402-hello-paid-api

small practice project to understand how x402 (HTTP 402 Payment Required) works.

i wanted to see what a "paywalled api" looks like when payment is part of the http flow instead of a separate checkout page.

## what this is

- a tiny FastAPI server with one paid endpoint (/weather)
- a small client script that calls it, sees the 402, and prints the payment requirements
- notes on what i learned

this is not production code. it's just me learning the x402 flow.

## how x402 works (my notes)

1. client requests a resource
2. server replies with 402 Payment Required + payment details
3. client signs/pays
4. client retries with payment proof
5. server verifies/settles (usually through a facilitator) and returns the resource

## run

`ash
python -m venv .venv
# windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn server:app --reload --port 8000
`

in another terminal:

`ash
python client.py
`

## what i still don't get

- how receipts should be stored/verified on the agent side
- how to stop an agent from overspending if it retries a lot
- what "real" production facilitator setup looks like

those questions are what i want to explore in the next projects.
## later note

I read more of the Coinbase/x402 docs. Real setup uses a facilitator (verify/settle) and the client sends a PAYMENT-SIGNATURE header. My mock server was just to understand the shape of the 402 response.
