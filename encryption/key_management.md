# Key Management Policy

This project simulates encryption key lifecycle management.

## Key Ownership
Encryption keys are managed by DevOps only.

## Key Rotation Policy
- Rotation frequency: monthly
- Rotation owner: DevOps
- Rotation method:
  1. Generate new symmetric key
  2. Replace previous key in `encryption/keys/`
  3. Re-encrypt datasets
  4. Archive previous key securely
  5. Update encryption logs

## Access Restrictions
- DataScientist: no access
- Analyst: no access
- DevOps: full access

## Security Rationale
This simulates cloud key rotation best practices (AWS KMS / Azure Key Vault).