# 🔐 PKI, Cryptography & Certificate Lifecycle Management Platform

Enterprise-grade Public Key Infrastructure (PKI) platform demonstrating certificate lifecycle management, OpenSSL automation, cryptographic operations, certificate inventory, monitoring, reporting, and Infrastructure as Code.

---

## 🚀 Enterprise PKI Solution

This project demonstrates the implementation of an enterprise-style Public Key Infrastructure (PKI) platform using OpenSSL, Python automation, DevSecOps practices, Infrastructure as Code, and comprehensive operational reporting.

# PKI, Cryptography & Certificate Lifecycle Management Platform

A runnable cybersecurity and systems-infrastructure portfolio project demonstrating a two-tier PKI, X.509 certificate issuance, applied cryptography, certificate discovery, inventory, expiry monitoring, revocation, compliance reporting, cross-platform administration and CI/CD.

## Recruiter highlights

- Offline-style Root CA and operational Issuing CA
- RSA and ECC certificates for TLS and client authentication
- CRL generation and certificate-chain validation
- Python lifecycle engine backed by SQLite
- CSV, JSON and HTML certificate dashboards
- AES-256-GCM, RSA-PSS, ECDSA and SHA-256 demonstrations
- PowerShell, Bash, SQL, Docker, Terraform, Ansible, Prometheus and Sentinel examples
- Automated tests and GitHub Actions
- Synthetic data only; private keys and secrets are excluded from source control

## Architecture

```text
Offline Root CA
      |
      v
Issuing CA -----> CRL
      |
      +----> TLS certificates
      +----> Client certificates
      +----> Device/service certificates
                    |
                    v
Discovery -> Policy checks -> Inventory DB -> Incidents -> Reports/Monitoring
```

## Run in VS Code

### Windows PowerShell

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python scripts\run_demo.py
python -m unittest discover -s tests -v
```

### Linux/macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python scripts/run_demo.py
python -m unittest discover -s tests -v
```

Open `evidence/reports/certificate_inventory.html` after the demo.

## Docker

```bash
docker compose up --build
```

## Recruiter review path

1. `docs/00-EXECUTIVE-SUMMARY.md`
2. `docs/03-SOLUTION-ARCHITECTURE.md`
3. `app/`, `openssl/`, `powershell/` and `bash/`
4. `evidence/reports/certificate_inventory.html`
5. `.github/workflows/ci.yml`
6. `docs/14-INTERVIEW-GUIDE.md`

## Security notice

This is a laboratory implementation. Never use laboratory keys in production. Production PKI requires HSM-backed keys, controlled key ceremonies, separation of duties, formal CP/CPS approval, hardened systems, audited administration and tested recovery procedures.
