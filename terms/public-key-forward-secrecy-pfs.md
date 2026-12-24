---
term: Public-Key Forward Secrecy (PFS)
slug: public-key-forward-secrecy-pfs
manual_locked: false
summary: For a key agreement protocol based on asymmetric cryptography, the property
  that ensures that a session key derived from a set of long-term public and private
  keys will not be compromised if one of the private keys is compromised in the future.
summary_source: SANS Glossary
aliases:
- Public-Key Forward Secrecy
- PFS
- Perfect Forward Secrecy (PFS)
- Perfect Forward Secrecy
- parallel file system
related_terms:
- key-agreement
- asymmetric-cryptography
- session-key
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77)
  url: https://csrc.nist.gov/glossary/term/pfs
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### SANS — SANS Glossary
> "For a key agreement protocol based on asymmetric cryptography, the property that ensures that a session key derived from a set of long-term public and private keys will not be compromised if one of the private keys is compromised in the future."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-77 Rev. 1)
> "An option that causes a new secret key to be created and shared through a new Diffie-Hellman key exchange for each IPsec SA. This provides protection against the use of compromised old keys that could be used to attack the newer derived keys still in use for integrity and confidentiality protection."
> Link: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy

### NIST CSRC — NIST CSRC (NIST SP 800-77)
> "An option available during quick mode that causes a new shared secret to be created through a Diffie-Hellman exchange for each IPsec SA."
> Link: https://csrc.nist.gov/glossary/term/pfs

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "For a key-agreement protocol based on asymmetric cryptography, the property that ensures that a session key derived from a set of long-term public and private keys will not be compromised if one of the private keys is compromised in the future. (See: Usage note and other discussion under "perfect forward secrecy".)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [key-agreement](key-agreement.md)
- [asymmetric-cryptography](asymmetric-cryptography.md)
- [session-key](session-key.md)
