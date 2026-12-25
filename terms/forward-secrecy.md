---
term: forward secrecy
slug: forward-secrecy
manual_locked: true
summary: The property that a later compromise of a long-term private key does not
  expose previously recorded sessions. It comes from creating new ephemeral keys for
  each session, for example with ECDHE, and discarding them afterwards. TLS 1.3 provides
  it through its (EC)DHE key exchange.
summary_source: theinfosecvault (written 2026-12-25)
aliases: []
related_terms:
- perfect-forward-secrecy-pfs
- integrity
- confidentiality
review_status: sourced_draft
review_reasons: []
sources:
- name: theinfosecvault
  ref: CISSP Zero to Hero glossary
  url: https://theinfosecvault.com
---

### Definition

The property that a later compromise of a long-term private key does not expose previously recorded sessions. It comes from creating new ephemeral keys for each session, for example with ECDHE, and discarding them afterwards. TLS 1.3 provides it through its (EC)DHE key exchange.

## Related Terms
- [perfect-forward-secrecy-pfs](perfect-forward-secrecy-pfs.md)
- [integrity](integrity.md)
- [confidentiality](confidentiality.md)
