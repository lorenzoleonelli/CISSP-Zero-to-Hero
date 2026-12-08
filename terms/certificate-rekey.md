---
term: certificate rekey
slug: certificate-rekey
manual_locked: false
summary: 'Per IETF RFC 4949, 1. (I) The act or process by which an existing public-key
  certificate has its key value changed by issuing a new certificate with a different
  (usually new) public key. (See: certificate renewal, certificate update, rekey.)
  Tutorial: For an X.509 public-key certificate, the essence of rekey is that the
  subject stays the same and a new public key is bound to that subject. Other changes
  are made, and the old certificate is revoked, only as required by the PKI and CPS
  in support of the rekey. If changes go beyond that, the process is a "certificate
  update". 2. (O) /MISSI/ The act or process by which a MISSI CA creates a new X.509
  public-key certificate that is identical to the old one, except the new one has
  (a) a new, different KEA key or (b) a new, different DSS key or (c) new, different
  KEA and DSS keys. The new certificate also has a different serial number and may
  have a different validity period. A new key creation date and maximum key lifetime
  period are assigned to each newly generated key. If a new KEA key is generated,
  that key is assigned a new KMID. The old certificate remains valid until it expires,
  but may not be further renewed, rekeyed, or updated.'
aliases: []
related_terms:
- certificate-renewal
- certificate-update
- rekey
- process
- public
- certificate
- value
- public-key
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949, 1. (I) The act or process by which an existing public-key certificate has its key value changed by issuing a new certificate with a different (usually new) public key. (See: certificate renewal, certificate update, rekey.) Tutorial: For an X.509 public-key certificate, the essence of rekey is that the subject stays the same and a new public key is bound to that subject. Other changes are made, and the old certificate is revoked, only as required by the PKI and CPS in support of the rekey. If changes go beyond that, the process is a "certificate update". 2. (O) /MISSI/ The act or process by which a MISSI CA creates a new X.509 public-key certificate that is identical to the old one, except the new one has (a) a new, different KEA key or (b) a new, different DSS key or (c) new, different KEA and DSS keys. The new certificate also has a different serial number and may have a different validity period. A new key creation date and maximum key lifetime period are assigned to each newly generated key. If a new KEA key is generated, that key is assigned a new KMID. The old certificate remains valid until it expires, but may not be further renewed, rekeyed, or updated.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949
> "1. (I) The act or process by which an existing public-key certificate has its key value changed by issuing a new certificate with a different (usually new) public key. (See: certificate renewal, certificate update, rekey.) Tutorial: For an X.509 public-key certificate, the essence of rekey is that the subject stays the same and a new public key is bound to that subject. Other changes are made, and the old certificate is revoked, only as required by the PKI and CPS in support of the rekey. If changes go beyond that, the process is a "certificate update". 2. (O) /MISSI/ The act or process by which a MISSI CA creates a new X.509 public-key certificate that is identical to the old one, except the new one has (a) a new, different KEA key or (b) a new, different DSS key or (c) new, different KEA and DSS keys. The new certificate also has a different serial number and may have a different validity period. A new key creation date and maximum key lifetime period are assigned to each newly generated key. If a new KEA key is generated, that key is assigned a new KMID. The old certificate remains valid until it expires, but may not be further renewed, rekeyed, or updated."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certificate-renewal](certificate-renewal.md)
- [certificate-update](certificate-update.md)
- [rekey](rekey.md)
- [process](process.md)
- [public](public.md)
- [certificate](certificate.md)
- [value](value.md)
- [public-key](public-key.md)
