---
term: Security Association (SA)
slug: security-association-sa
manual_locked: false
summary: 'Per NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022), a relationship established
  between two or more entities to enable them to protect data they exchange. Per IETF
  RFC 4949, 1. (I) A relationship established between two or more entities to enable
  them to protect data they exchange. (See: association, ISAKMP, SAD. Compare: session.)
  Tutorial: The relationship is represented by a set of data that is shared between
  the entities and is agreed upon and considered a contract between them. The data
  describes how the associated entities jointly use security services. The relationship
  is used to negotiate characteristics of security mechanisms, but the relationship
  is usually understood to exclude the mechanisms themselves. 2. (I) /IPsec/ A simplex
  (uni-directional) logical connection created for security purposes and implemented
  with either AH or ESP (but not both). The security services offered by a security
  association depend on the protocol (AH or ESP), the IPsec mode (transport or tunnel),
  the endpoints, and the election of optional services within the protocol. A security
  association is identified by a triple consisting of (a) a destination IP address,
  (b) a protocol (AH or ESP) identifier, and (c) a Security Parameter Index. 3. (O)
  "A set of policy and cryptographic keys that provide security services to network
  traffic that matches that policy". [R3740] (See: cryptographic association, group
  security association.) 4. (O) "The totality of communications and security mechanisms
  and functions (e.g., communications protocols, security protocols, security mechanisms
  and functions) that securely binds together two security contexts in different end
  systems or relay systems supporting the same information domain." [DoD6].'
aliases:
- Security Association
- SA
related_terms:
- association
- internet-security-association-and-key-management-protocol-isakmp
- session
- cryptographic-association
- group-security-association
- relationship
- contract
- negative-control-security
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/security_association
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-127)
  url: https://csrc.nist.gov/glossary/term/security_association
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77)
  url: https://csrc.nist.gov/glossary/term/security_association
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/security_association
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/security_association
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-127)
  url: https://csrc.nist.gov/glossary/term/security_association
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77)
  url: https://csrc.nist.gov/glossary/term/security_association
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/security_association
---

## Summary
Per NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022), a relationship established between two or more entities to enable them to protect data they exchange. Per IETF RFC 4949, 1. (I) A relationship established between two or more entities to enable them to protect data they exchange. (See: association, ISAKMP, SAD. Compare: session.) Tutorial: The relationship is represented by a set of data that is shared between the entities and is agreed upon and considered a contract between them. The data describes how the associated entities jointly use security services. The relationship is used to negotiate characteristics of security mechanisms, but the relationship is usually understood to exclude the mechanisms themselves. 2. (I) /IPsec/ A simplex (uni-directional) logical connection created for security purposes and implemented with either AH or ESP (but not both). The security services offered by a security association depend on the protocol (AH or ESP), the IPsec mode (transport or tunnel), the endpoints, and the election of optional services within the protocol. A security association is identified by a triple consisting of (a) a destination IP address, (b) a protocol (AH or ESP) identifier, and (c) a Security Parameter Index. 3. (O) "A set of policy and cryptographic keys that provide security services to network traffic that matches that policy". [R3740] (See: cryptographic association, group security association.) 4. (O) "The totality of communications and security mechanisms and functions (e.g., communications protocols, security protocols, security mechanisms and functions) that securely binds together two security contexts in different end systems or relay systems supporting the same information domain." [DoD6].

## Authoritative Sources
### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> "A relationship established between two or more entities to enable them to protect data they exchange."
> Link: https://csrc.nist.gov/glossary/term/security_association

### NIST CSRC — NIST CSRC (NIST SP 800-127)
> "The logical set of security parameters containing elements required for authentication, key establishment, and data encryption."
> Link: https://csrc.nist.gov/glossary/term/security_association

### NIST CSRC — NIST CSRC (NIST SP 800-77)
> "Set of values that define the features and protections applied to a connection."
> Link: https://csrc.nist.gov/glossary/term/security_association

### NIST CSRC — NIST CSRC (NIST SP 800-77 Rev. 1)
> "A set of values that define the features and protections applied to a connection."
> Link: https://csrc.nist.gov/glossary/term/security_association

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) A relationship established between two or more entities to enable them to protect data they exchange. (See: association, ISAKMP, SAD. Compare: session.) Tutorial: The relationship is represented by a set of data that is shared between the entities and is agreed upon and considered a contract between them. The data describes how the associated entities jointly use security services. The relationship is used to negotiate characteristics of security mechanisms, but the relationship is usually understood to exclude the mechanisms themselves. 2. (I) /IPsec/ A simplex (uni-directional) logical connection created for security purposes and implemented with either AH or ESP (but not both). The security services offered by a security association depend on the protocol (AH or ESP), the IPsec mode (transport or tunnel), the endpoints, and the election of optional services within the protocol. A security association is identified by a triple consisting of (a) a destination IP address, (b) a protocol (AH or ESP) identifier, and (c) a Security Parameter Index. 3. (O) "A set of policy and cryptographic keys that provide security services to network traffic that matches that policy". [R3740] (See: cryptographic association, group security association.) 4. (O) "The totality of communications and security mechanisms and functions (e.g., communications protocols, security protocols, security mechanisms and functions) that securely binds together two security contexts in different end systems or relay systems supporting the same information domain." [DoD6]"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> "A relationship established between two or more entities to enable them to protect data they exchange."
> Link: https://csrc.nist.gov/glossary/term/security_association

### NIST CSRC — NIST CSRC (NIST SP 800-127)
> "The logical set of security parameters containing elements required for authentication, key establishment, and data encryption."
> Link: https://csrc.nist.gov/glossary/term/security_association

### NIST CSRC — NIST CSRC (NIST SP 800-77)
> "Set of values that define the features and protections applied to a connection."
> Link: https://csrc.nist.gov/glossary/term/security_association

### NIST CSRC — NIST CSRC (NIST SP 800-77 Rev. 1)
> "A set of values that define the features and protections applied to a connection."
> Link: https://csrc.nist.gov/glossary/term/security_association

## Related Terms
- [association](association.md)
- [internet-security-association-and-key-management-protocol-isakmp](internet-security-association-and-key-management-protocol-isakmp.md)
- [session](session.md)
- [cryptographic-association](cryptographic-association.md)
- [group-security-association](group-security-association.md)
- [relationship](relationship.md)
- [contract](contract.md)
- [negative-control-security](negative-control-security.md)
