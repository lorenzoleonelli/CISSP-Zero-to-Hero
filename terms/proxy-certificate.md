---
term: proxy certificate
slug: proxy-certificate
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), an X.509 public-key
  certificate derived from an end-entity certificate, or from another proxy certificate,
  for the purpose of establishing proxies and delegating authorizations in the context
  of a PKI-based authentication system. [R3820] Tutorial: A proxy certificate has
  the following properties: - It contains a critical extension that (a) identifies
  it as a proxy certificate and (b) may contain a certification path length constraint
  and policy constraints. - It contains the public component of a key pair that is
  distinct from that associated with any other certificate. - It is signed by the
  private component of a key pair that is associated with an end-entity certificate
  or another proxy certificate. - Its associated private key can be used to sign only
  other proxy certificates (not end-entity certificates). - Its "subject" DN is derived
  from its "issuer" DN and is unique. - Its "issuer" DN is the "subject" DN of an
  end-entity certificate or another proxy certificate.'
aliases: []
related_terms:
- reference
- x-509-public-key-certificate
- entity
- certificate
- context
- authentication
- backup
- critical
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), an X.509 public-key certificate derived from an end-entity certificate, or from another proxy certificate, for the purpose of establishing proxies and delegating authorizations in the context of a PKI-based authentication system. [R3820] Tutorial: A proxy certificate has the following properties: - It contains a critical extension that (a) identifies it as a proxy certificate and (b) may contain a certification path length constraint and policy constraints. - It contains the public component of a key pair that is distinct from that associated with any other certificate. - It is signed by the private component of a key pair that is associated with an end-entity certificate or another proxy certificate. - Its associated private key can be used to sign only other proxy certificates (not end-entity certificates). - Its "subject" DN is derived from its "issuer" DN and is unique. - Its "issuer" DN is the "subject" DN of an end-entity certificate or another proxy certificate.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "An X.509 public-key certificate derived from an end-entity certificate, or from another proxy certificate, for the purpose of establishing proxies and delegating authorizations in the context of a PKI-based authentication system. [R3820] Tutorial: A proxy certificate has the following properties: - It contains a critical extension that (a) identifies it as a proxy certificate and (b) may contain a certification path length constraint and policy constraints. - It contains the public component of a key pair that is distinct from that associated with any other certificate. - It is signed by the private component of a key pair that is associated with an end-entity certificate or another proxy certificate. - Its associated private key can be used to sign only other proxy certificates (not end-entity certificates). - Its "subject" DN is derived from its "issuer" DN and is unique. - Its "issuer" DN is the "subject" DN of an end-entity certificate or another proxy certificate."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [reference](reference.md)
- [x-509-public-key-certificate](x-509-public-key-certificate.md)
- [entity](entity.md)
- [certificate](certificate.md)
- [context](context.md)
- [authentication](authentication.md)
- [backup](backup.md)
- [critical](critical.md)
