#!/usr/bin/env bash
set -euo pipefail
CERT="${1:-lab/pki/certs/web-server.crt}"; DAYS="${2:-90}"
openssl x509 -checkend "$((DAYS*86400))" -noout -in "$CERT" && echo "PASS: valid beyond $DAYS days" || { echo "ALERT: expiring/expired"; exit 2; }
