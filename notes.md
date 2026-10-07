# notes

- 402 means payment required. x402 uses it as a protocol signal.
- the server tells the client what payment options are accepted.
- the client pays and retries.
- a facilitator can verify/settle so the API server doesn't have to talk to chain directly.

open questions for later:
- where should the agent keep receipts?
- how to avoid paying twice when retrying?
- how to enforce a budget?
