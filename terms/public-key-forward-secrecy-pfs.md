---
term: Public-Key Forward Secrecy (PFS)
slug: public-key-forward-secrecy-pfs
manual_locked: false
summary: 'Per SANS, for a key agreement protocol based on asymmetric cryptography,
  the property that ensures that a session key derived from a set of long-term public
  and private keys will not be compromised if one of the private keys is compromised
  in the future. Per NIST CSRC (NIST SP 800-77), an option available during quick
  mode that causes a new shared secret to be created through a Diffie-Hellman exchange
  for each IPsec SA. Per IETF RFC 4949 (Informational / Cross-reference), for a key-agreement
  protocol based on asymmetric cryptography, the property that ensures that a session
  key derived from a set of long-term public and private keys will not be compromised
  if one of the private keys is compromised in the future. (See: Usage note and other
  discussion under "perfect forward secrecy".).'
aliases:
- Public-Key Forward Secrecy
- PFS
- Perfect Forward Secrecy (PFS)
- Perfect Forward Secrecy
related_terms:
- key-agreement
- protocol
- asymmetric-cryptography
- session-key
- public
- metadata-compromised
- quick-mode
- shared-secret
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77)
  url: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-77 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, for a key agreement protocol based on asymmetric cryptography, the property that ensures that a session key derived from a set of long-term public and private keys will not be compromised if one of the private keys is compromised in the future. Per NIST CSRC (NIST SP 800-77), an option available during quick mode that causes a new shared secret to be created through a Diffie-Hellman exchange for each IPsec SA. Per IETF RFC 4949 (Informational / Cross-reference), for a key-agreement protocol based on asymmetric cryptography, the property that ensures that a session key derived from a set of long-term public and private keys will not be compromised if one of the private keys is compromised in the future. (See: Usage note and other discussion under "perfect forward secrecy".).

## Authoritative Sources
### SANS — SANS Glossary
> "For a key agreement protocol based on asymmetric cryptography, the property that ensures that a session key derived from a set of long-term public and private keys will not be compromised if one of the private keys is compromised in the future."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-77)
> "An option available during quick mode that causes a new shared secret to be created through a Diffie-Hellman exchange for each IPsec SA."
> Link: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy

### NIST CSRC — NIST CSRC (NIST SP 800-77 Rev. 1)
> "An option that causes a new secret key to be created and shared through a new Diffie-Hellman key exchange for each IPsec SA. This provides protection against the use of compromised old keys that could be used to attack the newer derived keys still in use for integrity and confidentiality protection."
> Link: https://csrc.nist.gov/glossary/term/perfect_forward_secrecy

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "For a key-agreement protocol based on asymmetric cryptography, the property that ensures that a session key derived from a set of long-term public and private keys will not be compromised if one of the private keys is compromised in the future. (See: Usage note and other discussion under "perfect forward secrecy".)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [key-agreement](key-agreement.md)
- [protocol](protocol.md)
- [asymmetric-cryptography](asymmetric-cryptography.md)
- [session-key](session-key.md)
- [public](public.md)
- [metadata-compromised](metadata-compromised.md)
- [quick-mode](quick-mode.md)
- [shared-secret](shared-secret.md)
