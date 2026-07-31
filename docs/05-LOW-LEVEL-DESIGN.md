# Low-Level Design

Root RSA-4096/SHA-256; Issuing RSA-3072/SHA-256; server RSA-2048 or ECDSA P-256. SHA-256 fingerprints are database identifiers. Scans are idempotent. Expiry status is calculated from UTC validity dates and a configurable warning window.