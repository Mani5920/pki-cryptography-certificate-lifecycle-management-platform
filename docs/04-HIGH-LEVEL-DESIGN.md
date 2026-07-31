# High-Level Design

Trust hierarchy: Root CA -> Issuing CA -> server/client certificates. Profiles separate CA, TLS server and client-authentication usages. Lifecycle: request, approve, issue, deploy, monitor, renew/revoke and archive.