---
term: digital envelope
slug: digital-envelope
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a combination of (a)
  encrypted content data (of any kind) intended for a recipient and (b) the content
  encryption key in an encrypted form that has been prepared for the use of the recipient.
  Usage: In IDOCs, the term SHOULD be defined at the point of first use because, although
  the term is defined in PKCS #7 and used in S/MIME, it is not widely known. Tutorial:
  Digital enveloping is not simply a synonym for implementing data confidentiality
  with encryption; digital enveloping is a hybrid encryption scheme to "seal" a message
  or other data, by encrypting the data and sending both it and a protected form of
  the key to the intended recipient, so that no one other than the intended recipient
  can "open" the message. In PKCS #7, it means first encrypting the data using a symmetric
  encryption algorithm and a secret key, and then encrypting the secret key using
  an asymmetric encryption algorithm and the public key of the intended recipient.
  In S/MIME, additional methods are defined for encrypting the content encryption
  key.'
aliases: []
related_terms:
- reference
- encryption-key
- first
- pkcs-7
- secure-multipurpose-internet-mail-extensions-s-mime
- data-confidentiality
- encryption
- hybrid-encryption
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a combination of (a) encrypted content data (of any kind) intended for a recipient and (b) the content encryption key in an encrypted form that has been prepared for the use of the recipient. Usage: In IDOCs, the term SHOULD be defined at the point of first use because, although the term is defined in PKCS #7 and used in S/MIME, it is not widely known. Tutorial: Digital enveloping is not simply a synonym for implementing data confidentiality with encryption; digital enveloping is a hybrid encryption scheme to "seal" a message or other data, by encrypting the data and sending both it and a protected form of the key to the intended recipient, so that no one other than the intended recipient can "open" the message. In PKCS #7, it means first encrypting the data using a symmetric encryption algorithm and a secret key, and then encrypting the secret key using an asymmetric encryption algorithm and the public key of the intended recipient. In S/MIME, additional methods are defined for encrypting the content encryption key.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A combination of (a) encrypted content data (of any kind) intended for a recipient and (b) the content encryption key in an encrypted form that has been prepared for the use of the recipient. Usage: In IDOCs, the term SHOULD be defined at the point of first use because, although the term is defined in PKCS #7 and used in S/MIME, it is not widely known. Tutorial: Digital enveloping is not simply a synonym for implementing data confidentiality with encryption; digital enveloping is a hybrid encryption scheme to "seal" a message or other data, by encrypting the data and sending both it and a protected form of the key to the intended recipient, so that no one other than the intended recipient can "open" the message. In PKCS #7, it means first encrypting the data using a symmetric encryption algorithm and a secret key, and then encrypting the secret key using an asymmetric encryption algorithm and the public key of the intended recipient. In S/MIME, additional methods are defined for encrypting the content encryption key."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [reference](reference.md)
- [encryption-key](encryption-key.md)
- [first](first.md)
- [pkcs-7](pkcs-7.md)
- [secure-multipurpose-internet-mail-extensions-s-mime](secure-multipurpose-internet-mail-extensions-s-mime.md)
- [data-confidentiality](data-confidentiality.md)
- [encryption](encryption.md)
- [hybrid-encryption](hybrid-encryption.md)
