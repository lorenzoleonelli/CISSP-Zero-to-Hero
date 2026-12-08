---
term: Bastion Host
slug: bastion-host
manual_locked: false
summary: 'Per SANS, a bastion host has been hardened in anticipation of vulnerabilities
  that have not been discovered yet. Per IETF RFC 4949 (Informational / Cross-reference),
  a strongly protected computer that is in a network protected by a firewall (or is
  part of a firewall) and is the only host (or one of only a few) in the network that
  can be directly accessed from networks on the other side of the firewall. (See:
  firewall.) Tutorial: Filtering routers in a firewall typically restrict traffic
  from the outside network to reaching just one host, the bastion host, which usually
  is part of the firewall. Since only this one host can be directly attacked, only
  this one host needs to be very strongly protected, so security can be maintained
  more easily and less expensively. However, to allow legitimate internal and external
  users to access application resources through the firewall, higher-layer protocols
  and services need to be relayed and forwarded by the bastion host. Some services
  (e.g., DNS and SMTP) have forwarding built in; other services (e.g., TELNET and
  FTP) require a proxy server on the bastion host.'
aliases: []
related_terms:
- firewall
- reference
- computer
- network
- negative-control-security
- access
- application
- telnet
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a bastion host has been hardened in anticipation of vulnerabilities that have not been discovered yet. Per IETF RFC 4949 (Informational / Cross-reference), a strongly protected computer that is in a network protected by a firewall (or is part of a firewall) and is the only host (or one of only a few) in the network that can be directly accessed from networks on the other side of the firewall. (See: firewall.) Tutorial: Filtering routers in a firewall typically restrict traffic from the outside network to reaching just one host, the bastion host, which usually is part of the firewall. Since only this one host can be directly attacked, only this one host needs to be very strongly protected, so security can be maintained more easily and less expensively. However, to allow legitimate internal and external users to access application resources through the firewall, higher-layer protocols and services need to be relayed and forwarded by the bastion host. Some services (e.g., DNS and SMTP) have forwarding built in; other services (e.g., TELNET and FTP) require a proxy server on the bastion host.

## Authoritative Sources
### SANS — SANS Glossary
> "A bastion host has been hardened in anticipation of vulnerabilities that have not been discovered yet."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A strongly protected computer that is in a network protected by a firewall (or is part of a firewall) and is the only host (or one of only a few) in the network that can be directly accessed from networks on the other side of the firewall. (See: firewall.) Tutorial: Filtering routers in a firewall typically restrict traffic from the outside network to reaching just one host, the bastion host, which usually is part of the firewall. Since only this one host can be directly attacked, only this one host needs to be very strongly protected, so security can be maintained more easily and less expensively. However, to allow legitimate internal and external users to access application resources through the firewall, higher-layer protocols and services need to be relayed and forwarded by the bastion host. Some services (e.g., DNS and SMTP) have forwarding built in; other services (e.g., TELNET and FTP) require a proxy server on the bastion host."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [firewall](firewall.md)
- [reference](reference.md)
- [computer](computer.md)
- [network](network.md)
- [negative-control-security](negative-control-security.md)
- [access](access.md)
- [application](application.md)
- [telnet](telnet.md)
