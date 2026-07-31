# Cryptography Design

AES-256-GCM provides authenticated encryption. RSA-PSS/SHA-256 and ECDSA P-256/SHA-256 demonstrate digital signatures. SHA-256 provides fingerprints and digests. Nonces must never be reused with the same GCM key. Production key generation, storage, rotation, backup and destruction require approved procedures.