---
term: Forward Secrecy
slug: forward-secrecy
summary: The property that a later compromise of a long-term private key does not
  expose previously recorded sessions. It comes from creating new ephemeral keys for
  each session, for example with ECDHE, and discarding them afterwards. TLS 1.3 provides
  it through its (EC)DHE key exchange.
summary_source: theinfosecvault
aliases: []
related_terms:
- private-key
- transport-layer-security-tls
- key-exchange-ke
review_status: verified
sources:
- name: Personal
  ref: theinfosecvault
  url: https://theinfosecvault.com
- name: NIST CSRC
  ref: NIST CSRC (NIST IR 8547)
  url: https://csrc.nist.gov/glossary/term/forward_secrecy
---

### Personal — theinfosecvault
> The property that a later compromise of a long-term private key does not expose previously recorded sessions. It comes from creating new ephemeral keys for each session, for example with ECDHE, and discarding them afterwards. TLS 1.3 provides it through its (EC)DHE key exchange.
> Link: https://theinfosecvault.com

### NIST CSRC — NIST CSRC (NIST IR 8547)
> Providing protection against the use of compromised old keys that could be used to attack the newer derived keys still in use for integrity and confidentiality protection.
> Link: https://csrc.nist.gov/glossary/term/forward_secrecy

## Related Terms
- [private-key](private-key.md)
- [transport-layer-security-tls](transport-layer-security-tls.md)
- [key-exchange-ke](key-exchange-ke.md)
