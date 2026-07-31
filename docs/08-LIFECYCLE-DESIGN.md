# Certificate Lifecycle Design

Discovery collects file/store/endpoint certificates. Inventory records owner, service, environment, issuer, validity, SAN, algorithm and status. Renewal begins before expiry, uses a new key where policy requires, validates deployment and retires the old certificate. Revocation updates CA state and publishes a CRL.