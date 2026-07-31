# Test Strategy

Unit tests cover parsing, signature verification, cryptographic round trips and database incidents. Integration tests generate the hierarchy, issue certificates, generate a CRL, validate the chain and create reports. Acceptance commands: `python scripts/run_demo.py` and `python -m unittest discover -s tests -v`.