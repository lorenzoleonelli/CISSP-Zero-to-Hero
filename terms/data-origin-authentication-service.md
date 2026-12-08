---
term: data origin authentication service
slug: data-origin-authentication-service
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a security service
  that verifies the identity of a system entity that is claimed to be the original
  source of received data. (See: authentication, authentication service.) Tutorial:
  This service is provided to any system entity that receives or holds the data. Unlike
  peer entity authentication service, this service is independent of any association
  between the originator and the recipient, and the data in question may have originated
  at any time in the past. A digital signature mechanism can be used to provide this
  service, because someone who does not know the private key cannot forge the correct
  signature. However, by using the signer''s public key, anyone can verify the origin
  of correctly signed data. This service is usually bundled with connectionless data
  integrity service. (See: "relationship between data integrity service and authentication
  services" under "data integrity service".'
aliases: []
related_terms:
- authentication
- authentication-service
- reference
- security-service
- identity
- system-entity
- service
- peer-entity-authentication-service
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a security service that verifies the identity of a system entity that is claimed to be the original source of received data. (See: authentication, authentication service.) Tutorial: This service is provided to any system entity that receives or holds the data. Unlike peer entity authentication service, this service is independent of any association between the originator and the recipient, and the data in question may have originated at any time in the past. A digital signature mechanism can be used to provide this service, because someone who does not know the private key cannot forge the correct signature. However, by using the signer's public key, anyone can verify the origin of correctly signed data. This service is usually bundled with connectionless data integrity service. (See: "relationship between data integrity service and authentication services" under "data integrity service".

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A security service that verifies the identity of a system entity that is claimed to be the original source of received data. (See: authentication, authentication service.) Tutorial: This service is provided to any system entity that receives or holds the data. Unlike peer entity authentication service, this service is independent of any association between the originator and the recipient, and the data in question may have originated at any time in the past. A digital signature mechanism can be used to provide this service, because someone who does not know the private key cannot forge the correct signature. However, by using the signer's public key, anyone can verify the origin of correctly signed data. This service is usually bundled with connectionless data integrity service. (See: "relationship between data integrity service and authentication services" under "data integrity service"."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [authentication](authentication.md)
- [authentication-service](authentication-service.md)
- [reference](reference.md)
- [security-service](security-service.md)
- [identity](identity.md)
- [system-entity](system-entity.md)
- [service](service.md)
- [peer-entity-authentication-service](peer-entity-authentication-service.md)
