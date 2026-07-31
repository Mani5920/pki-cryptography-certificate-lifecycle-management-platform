# Threat Model

Key threats: CA key theft, unauthorised issuance, expiry outages, weak algorithms, Git secret leakage, stale CRLs and inventory tampering. Controls: HSM, offline Root, RBAC, approvals, monitoring, `.gitignore`, secret scanning, CRL freshness checks, least privilege and audit logs.