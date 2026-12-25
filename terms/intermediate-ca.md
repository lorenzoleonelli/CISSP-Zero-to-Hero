---
term: Intermediate CA
slug: intermediate-ca
summary: A certification authority whose certificate is issued by a higher CA, usually
  the root, and which issues certificates to end entities or to further subordinate
  CAs. It lets the root CA key stay offline and limits the damage if an issuing CA
  is compromised.
summary_source: theinfosecvault
aliases:
- intermediate certification authority
related_terms:
- certification
- certificate-authority-ca
review_status: verified
sources:
- name: Personal
  ref: theinfosecvault
  url: https://theinfosecvault.com
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### Personal — theinfosecvault
> A certification authority whose certificate is issued by a higher CA, usually the root, and which issues certificates to end entities or to further subordinate CAs. It lets the root CA key stay offline and limits the damage if an issuing CA is compromised.
> Link: https://theinfosecvault.com

### IETF RFC 4949 — IETF RFC 4949
> (D) The CA that issues a cross-certificate to another CA. [X509] (See: cross-certification.)
>
> Deprecated Term: IDOCs SHOULD NOT use this term because it is not widely known and mixes concepts in a potentially misleading way. For example, suppose that end entity 1 ("EE1) is in one PKI ("PKI1"), end entity 2 ("EE2) is in another PKI ("PKI2"), and the root in PKI1 ("CA1") cross-certifies the root CA in PKI2 ("CA2"). Then, if EE1 constructs the certification path CA1-to-CA2-to-EE2 to validate a certificate of EE2, conventional English usage would describe CA2 as being in the "intermediate" position in that path, not CA1.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [certification](certification.md)
- [certificate-authority-ca](certificate-authority-ca.md)
