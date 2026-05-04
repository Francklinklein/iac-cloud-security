# Encryption at Rest

This project simulates encryption at rest for local datasets using symmetric encryption.

## Method
- Algorithm: AES-based symmetric encryption (via Fernet / cryptography)
- Scope:
  - `data/raw/`
  - `data/curated/`
- Encrypted files stored as `.enc`

## Key Storage
Encryption keys are stored separately in:

`encryption/keys/`

This simulates a dedicated key management service (KMS).

## Access Policy
Only DevOps is allowed to access encryption keys.

- DataScientist: ❌ No key access
- Analyst: ❌ No key access
- DevOps: ✅ Key access

## Security Rationale
This approach simulates cloud encryption-at-rest (e.g., SSE-KMS in AWS / Key Vault in Azure).