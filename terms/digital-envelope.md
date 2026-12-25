---
term: digital envelope
slug: digital-envelope
summary: A combination of (a) encrypted content data (of any kind) intended for a
  recipient and (b) the content encryption key in an encrypted form that has been
  prepared for the use of the recipient.
summary_source: IETF RFC 4949
aliases: []
related_terms: []
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

### IETF RFC 4949 — IETF RFC 4949
> (I) A combination of (a) encrypted content data (of any kind) intended for a recipient and (b) the content encryption key in an encrypted form that has been prepared for the use of the recipient.
>
> Usage: In IDOCs, the term SHOULD be defined at the point of first use because, although the term is defined in PKCS #7 and used in S/MIME, it is not widely known.
>
> Tutorial: Digital enveloping is not simply a synonym for implementing data confidentiality with encryption; digital enveloping is a hybrid encryption scheme to "seal" a message or other data, by encrypting the data and sending both it and a protected form of the key to the intended recipient, so that no one other than the intended recipient can "open" the message. In PKCS #7, it means first encrypting the data using a symmetric encryption algorithm and a secret key, and then encrypting the secret key using an asymmetric encryption algorithm and the public key of the intended recipient. In S/MIME, additional methods are defined for encrypting the content encryption key.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### SANS — SANS Glossary
> A digital envelope is an encrypted message with the encrypted session key.
> Link: https://www.sans.org/security-resources/glossary-of-terms
