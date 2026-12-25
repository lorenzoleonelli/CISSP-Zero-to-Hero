---
term: Man-in-the-Middle Attack (MITM)
slug: man-in-the-middle-attack-mitm
summary: A form of active wiretapping attack in which the attacker intercepts and
  selectively modifies communicated data to masquerade as one or more of the entities
  involved in a communication association.
summary_source: IETF RFC 4949
aliases:
- MITM
related_terms:
- wiretapping
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

### IETF RFC 4949 — IETF RFC 4949
> (I) A form of active wiretapping attack in which the attacker intercepts and selectively modifies communicated data to masquerade as one or more of the entities involved in a communication association. (See: hijack attack, piggyback attack.)
>
> Tutorial: For example, suppose Alice and Bob try to establish a session key by using the Diffie-Hellman-Merkle algorithm without data origin authentication service. A "man in the middle" could (a) block direct communication between Alice and Bob and then (b) masquerade as Alice sending data to Bob, (c) masquerade as Bob sending data to Alice, (d) establish separate session keys with each of them, and (e) function as a clandestine proxy server between them to capture or modify sensitive information that Alice and Bob think they are sending only to each other.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### SANS — SANS Glossary
> A man-in-the-middle attack is a type of cyber attack in which the attacker secretly intercepts and relays messages between two parties who believe they are communicating directly with each other. The attack is a type of eavesdropping in which the attacker intercepts and then controls the entire conversation.
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [wiretapping](wiretapping.md)
