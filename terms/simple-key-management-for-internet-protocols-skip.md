---
term: Simple Key Management for Internet Protocols (SKIP)
slug: simple-key-management-for-internet-protocols-skip
manual_locked: false
summary: A key-distribution protocol that uses hybrid encryption to convey session
  keys that are used to encrypt data in IP packets.
summary_source: IETF RFC 4949 (Informational / Cross-reference)
aliases:
- Simple Key Management for Internet Protocols
- SKIP
related_terms:
- hybrid-encryption
- session
- encrypt
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> A key-distribution protocol that uses hybrid encryption to convey session keys that are used to encrypt data in IP packets. (See:  SKIP reference in [R2356].)
>
> Tutorial: SKIP was designed by Ashar Aziz and Whitfield Diffie at Sun Microsystems and proposed as the standard key management protocol for IPsec, but IKE was chosen instead. Although IKE is mandatory for an IPsec implementation, the use of SKIP is not excluded.
>
> SKIP uses the Diffie-Hellman-Merkle algorithm (or could use another key-agreement algorithm) to generate a key-encrypting key for use between two entities. A session key is used with a symmetric algorithm to encrypt data in one or more IP packets that are to be sent from one entity to the other. A symmetric KEK is established and used to encrypt the session key, and the encrypted session key is placed in a SKIP header that is added to each IP packet that is encrypted with that session key.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "See: Simple Key Management for Internet Protocols."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [hybrid-encryption](hybrid-encryption.md)
- [session](session.md)
- [encrypt](encrypt.md)
