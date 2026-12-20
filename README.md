# -mi-nft-proyecto

Contrato NFT con Archetype para mint con invites y bonos.

## Withdraw guardian — disabled

`scripts/withdraw_guardian.py` is intentionally disabled. Running it exits with
code `2` before reading environment variables, initializing an RPC provider,
loading a private key, or creating/signing/broadcasting a transaction.

The former LLM-gated transfer path is removed. An LLM response is not an
authorization mechanism. Do not restore automatic signing or broadcasting in
this entry point.

Run the fail-closed negative tests with:

```bash
python3 -m unittest discover -s tests -v
```
