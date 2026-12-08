---
term: Transport Mode
slug: transport-mode
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-77), iPsec mode that does not create a new IP
  header for each protected packet. Per IETF RFC 4949 (Informational / Cross-reference),
  one of two ways to apply AH or ESP to protect data packets; in this mode, the IPsec
  protocol encapsulates (i.e., the protection applies to) the packets of an IPS Transport-Layer
  protocol (e.g., TCP, UDP), which normally is carried directly above IP in an IPS
  protocol stack. (Compare: tunnel mode.) Tutorial: An IPsec transport-mode security
  association is always between two hosts; neither end has the role of a security
  gateway. Whenever either end of an IPsec security association is a security gateway,
  the association is required to be in tunnel mode.'
aliases: []
related_terms:
- tunnel-mode
- internet-protocol-security-ipsec
- header
- packet
- reference
- protocol
- protection
- specialty-area-sa
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77)
  url: https://csrc.nist.gov/glossary/term/transport_mode
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/transport_mode
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-77), iPsec mode that does not create a new IP header for each protected packet. Per IETF RFC 4949 (Informational / Cross-reference), one of two ways to apply AH or ESP to protect data packets; in this mode, the IPsec protocol encapsulates (i.e., the protection applies to) the packets of an IPS Transport-Layer protocol (e.g., TCP, UDP), which normally is carried directly above IP in an IPS protocol stack. (Compare: tunnel mode.) Tutorial: An IPsec transport-mode security association is always between two hosts; neither end has the role of a security gateway. Whenever either end of an IPsec security association is a security gateway, the association is required to be in tunnel mode.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-77)
> "IPsec mode that does not create a new IP header for each protected packet."
> Link: https://csrc.nist.gov/glossary/term/transport_mode

### NIST CSRC — NIST CSRC (NIST SP 800-77 Rev. 1)
> "An IPsec mode that does not create an additional IP header for each protected packet."
> Link: https://csrc.nist.gov/glossary/term/transport_mode

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "One of two ways to apply AH or ESP to protect data packets; in this mode, the IPsec protocol encapsulates (i.e., the protection applies to) the packets of an IPS Transport-Layer protocol (e.g., TCP, UDP), which normally is carried directly above IP in an IPS protocol stack. (Compare: tunnel mode.) Tutorial: An IPsec transport-mode security association is always between two hosts; neither end has the role of a security gateway. Whenever either end of an IPsec security association is a security gateway, the association is required to be in tunnel mode."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [tunnel-mode](tunnel-mode.md)
- [internet-protocol-security-ipsec](internet-protocol-security-ipsec.md)
- [header](header.md)
- [packet](packet.md)
- [reference](reference.md)
- [protocol](protocol.md)
- [protection](protection.md)
- [specialty-area-sa](specialty-area-sa.md)
