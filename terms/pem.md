---
term: PEM
slug: pem
manual_locked: false
summary: An Internet protocol to provide data confidentiality, data integrity, and
  data origin authentication for electronic mail. [R1421, R1422].
summary_source: IETF RFC 4949 (Informational / Cross-reference)
aliases:
- Privacy Enhanced Mail (PEM)
- Privacy Enhanced Mail
related_terms:
- dkim
- mime-object-security-services-moss
- message-security-protocol-msp
- fortezza-trademark
- secure-multipurpose-internet-mail-extensions-s-mime
- internet-protocol-ip
- data-confidentiality
- data-integrity
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "See: Privacy Enhanced Mail."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> An Internet protocol to provide data confidentiality, data integrity, and data origin authentication for electronic mail. [R1421, R1422]. (Compare: DKIM, MOSS, MSP, PGP, S/MIME.)
>
> Tutorial: PEM encrypts messages with a symmetric algorithm (originally, DES in CBC mode), provides distribution for the symmetric keys by encrypting them with an asymmetric algorithm (originally, RSA), and signs messages with an asymmetric encryption algorithm over a cryptographic hash (originally, RSA over either MD2 or MD5). To establish ownership of public keys, PEM uses a certification hierarchy, with X.509 public-key certificates and X.509 CRLs that are signed with an asymmetric encryption algorithm over a cryptographic hash (originally, RSA over MD2).
>
> PEM is designed to be compatible with a wide range of key management methods, but is limited to specifying security services only for text messages and, like MOSS, has not been widely implemented in the Internet.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [dkim](dkim.md)
- [mime-object-security-services-moss](mime-object-security-services-moss.md)
- [message-security-protocol-msp](message-security-protocol-msp.md)
- [fortezza-trademark](fortezza-trademark.md)
- [secure-multipurpose-internet-mail-extensions-s-mime](secure-multipurpose-internet-mail-extensions-s-mime.md)
- [internet-protocol-ip](internet-protocol-ip.md)
- [data-confidentiality](data-confidentiality.md)
- [data-integrity](data-integrity.md)
