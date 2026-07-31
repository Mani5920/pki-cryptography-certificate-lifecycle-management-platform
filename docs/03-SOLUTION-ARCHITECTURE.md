# Solution Architecture

Root CA signs only the Issuing CA. The Issuing CA signs end-entity certificates. The Python layer discovers and parses certificates, evaluates policy, writes SQLite inventory and incidents, then exports CSV, JSON and HTML. PowerShell/Bash support Windows/Linux operations. Prometheus and Sentinel examples show monitoring. Terraform/Ansible show infrastructure integration.