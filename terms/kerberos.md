---
term: Kerberos
slug: kerberos
manual_locked: false
summary: 'Per SANS, a system developed at the Massachusetts Institute of Technology
  that depends on passwords and symmetric cryptography (DES) to implement ticket-based,
  peer entity authentication service and access control service distributed in a client-server
  network environment. Per NIST CSRC (NIST SP 800-47, NIST SP 1800-25B, NIST SP 1800-26B),
  an authentication system developed at the Massachusetts Institute of Technology
  (MIT). Kerberos is designed to enable two parties to exchange private information
  across a public network. Per IETF RFC 4949 (Informational / Cross-reference), a
  system developed at the Massachusetts Institute of Technology that depends on passwords
  and symmetric cryptography (DES) to implement ticket-based, peer entity authentication
  service and access control service distributed in a client-server network environment.
  [R4120, Stei] (See: realm.) Tutorial: Kerberos was originally developed by Project
  Athena and is named for the mythical three-headed dog that guards Hades. The system
  architecture includes authentication servers and ticket- granting servers that function
  as an ACC and a KDC. RFC 4556 describes extensions to the Kerberos specification
  that modify the initial authentication exchange between a client and the KDC. The
  extensions employ public-key cryptography to enable the client and KDC to mutually
  authenticate and establish shared, symmetric keys that are used to complete the
  exchange. (See: PKINIT.).'
aliases: []
related_terms:
- realm
- pkinit
- backup
- symmetric-cryptography
- ticket
- peer-entity-authentication-service
- access-control-service
- client
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-47, NIST SP 1800-25B, NIST SP 1800-26B)
  url: https://csrc.nist.gov/glossary/term/kerberos
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/kerberos
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/kerberos
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/kerberos
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/kerberos
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a system developed at the Massachusetts Institute of Technology that depends on passwords and symmetric cryptography (DES) to implement ticket-based, peer entity authentication service and access control service distributed in a client-server network environment. Per NIST CSRC (NIST SP 800-47, NIST SP 1800-25B, NIST SP 1800-26B), an authentication system developed at the Massachusetts Institute of Technology (MIT). Kerberos is designed to enable two parties to exchange private information across a public network. Per IETF RFC 4949 (Informational / Cross-reference), a system developed at the Massachusetts Institute of Technology that depends on passwords and symmetric cryptography (DES) to implement ticket-based, peer entity authentication service and access control service distributed in a client-server network environment. [R4120, Stei] (See: realm.) Tutorial: Kerberos was originally developed by Project Athena and is named for the mythical three-headed dog that guards Hades. The system architecture includes authentication servers and ticket- granting servers that function as an ACC and a KDC. RFC 4556 describes extensions to the Kerberos specification that modify the initial authentication exchange between a client and the KDC. The extensions employ public-key cryptography to enable the client and KDC to mutually authenticate and establish shared, symmetric keys that are used to complete the exchange. (See: PKINIT.).

## Authoritative Sources
### SANS — SANS Glossary
> "A system developed at the Massachusetts Institute of Technology that depends on passwords and symmetric cryptography (DES) to implement ticket-based, peer entity authentication service and access control service distributed in a client-server network environment."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-47, NIST SP 1800-25B, NIST SP 1800-26B)
> "An authentication system developed at the Massachusetts Institute of Technology (MIT). Kerberos is designed to enable two parties to exchange private information across a public network."
> Link: https://csrc.nist.gov/glossary/term/kerberos

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "A widely used authentication protocol developed at MIT. In “classic” Kerberos, users share a secret password with a Key Distribution Center (KDC). The user (Alice) who wishes to communicate with another user (Bob) authenticates to the KDC and the KDC furnishes a “ticket” to use to authenticate with Bob.
See SP 800-63C Section 11.2 for more information."
> Link: https://csrc.nist.gov/glossary/term/kerberos

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "A network authentication protocol that is designed to provide strong authentication for client/server applications by using symmetric-key cryptography."
> Link: https://csrc.nist.gov/glossary/term/kerberos

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> "A means of verifying the identities of principals on an open network. Kerberos accomplishes this without relying on the authentication, trustworthiness, or physical security of hosts while assuming all packets can be read, modified and inserted at will. Kerberos uses a trust broker model and symmetric cryptography to provide authentication and authorization of users and systems on the network."
> Link: https://csrc.nist.gov/glossary/term/kerberos

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "A widely used authentication protocol developed at MIT. In “classic” Kerberos, users share a secret password with a Key Distribution Center (KDC). The user, Alice, who wishes to communicate with another user, Bob, authenticates to the KDC and is furnished a “ticket” by the KDC to use to authenticate with Bob."
> Link: https://csrc.nist.gov/glossary/term/kerberos

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A system developed at the Massachusetts Institute of Technology that depends on passwords and symmetric cryptography (DES) to implement ticket-based, peer entity authentication service and access control service distributed in a client-server network environment. [R4120, Stei] (See: realm.) Tutorial: Kerberos was originally developed by Project Athena and is named for the mythical three-headed dog that guards Hades. The system architecture includes authentication servers and ticket- granting servers that function as an ACC and a KDC. RFC 4556 describes extensions to the Kerberos specification that modify the initial authentication exchange between a client and the KDC. The extensions employ public-key cryptography to enable the client and KDC to mutually authenticate and establish shared, symmetric keys that are used to complete the exchange. (See: PKINIT.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [realm](realm.md)
- [pkinit](pkinit.md)
- [backup](backup.md)
- [symmetric-cryptography](symmetric-cryptography.md)
- [ticket](ticket.md)
- [peer-entity-authentication-service](peer-entity-authentication-service.md)
- [access-control-service](access-control-service.md)
- [client](client.md)
