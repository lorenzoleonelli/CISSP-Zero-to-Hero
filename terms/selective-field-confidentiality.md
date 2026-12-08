---
term: selective-field confidentiality
slug: selective-field-confidentiality
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a data confidentiality
  service that preserves confidentiality for one or more parts (i.e., fields) of each
  packet. (See: selective-field integrity.) Tutorial: Data confidentiality service
  usually is applied to entire SDUs, but some situations might require protection
  of only part of each packet. For example, when Alice uses a debit card at an automated
  teller machine (ATM), perhaps only her PIN is enciphered for confidentiality when
  her transaction request is transmitted from the ATM to her bank''s computer. In
  any given operational situation, there could be many different reasons for using
  selective field confidentiality. In the ATM example, there are at least four possibilities:
  The service may provide a fail-safe mode of operation, ensuring that the bank can
  still process transactions (although with some risk) even when the encryption system
  fails. It may make messages easier to work with when doing system fault isolation.
  It may avoid problems with laws that prevent shipping enciphered data across international
  borders. It may improve efficiency by reducing processing load at a central computer
  site.'
aliases: []
related_terms:
- selective-field-integrity
- reference
- data-confidentiality-service
- confidentiality
- packet
- protection
- key-transport-automated
- transaction
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a data confidentiality service that preserves confidentiality for one or more parts (i.e., fields) of each packet. (See: selective-field integrity.) Tutorial: Data confidentiality service usually is applied to entire SDUs, but some situations might require protection of only part of each packet. For example, when Alice uses a debit card at an automated teller machine (ATM), perhaps only her PIN is enciphered for confidentiality when her transaction request is transmitted from the ATM to her bank's computer. In any given operational situation, there could be many different reasons for using selective field confidentiality. In the ATM example, there are at least four possibilities: The service may provide a fail-safe mode of operation, ensuring that the bank can still process transactions (although with some risk) even when the encryption system fails. It may make messages easier to work with when doing system fault isolation. It may avoid problems with laws that prevent shipping enciphered data across international borders. It may improve efficiency by reducing processing load at a central computer site.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A data confidentiality service that preserves confidentiality for one or more parts (i.e., fields) of each packet. (See: selective-field integrity.) Tutorial: Data confidentiality service usually is applied to entire SDUs, but some situations might require protection of only part of each packet. For example, when Alice uses a debit card at an automated teller machine (ATM), perhaps only her PIN is enciphered for confidentiality when her transaction request is transmitted from the ATM to her bank's computer. In any given operational situation, there could be many different reasons for using selective field confidentiality. In the ATM example, there are at least four possibilities: The service may provide a fail-safe mode of operation, ensuring that the bank can still process transactions (although with some risk) even when the encryption system fails. It may make messages easier to work with when doing system fault isolation. It may avoid problems with laws that prevent shipping enciphered data across international borders. It may improve efficiency by reducing processing load at a central computer site."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [selective-field-integrity](selective-field-integrity.md)
- [reference](reference.md)
- [data-confidentiality-service](data-confidentiality-service.md)
- [confidentiality](confidentiality.md)
- [packet](packet.md)
- [protection](protection.md)
- [key-transport-automated](key-transport-automated.md)
- [transaction](transaction.md)
