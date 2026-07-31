#!/usr/bin/env bash
set -euo pipefail
sudo cp "${1:-lab/pki/root/certs/root-ca.crt}" /usr/local/share/ca-certificates/portfolio-root-ca.crt
sudo update-ca-certificates
