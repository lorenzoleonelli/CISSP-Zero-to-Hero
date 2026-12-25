---
term: persona certificate
slug: persona-certificate
summary: 'An X.509 certificate issued to a system entity that wishes to use a persona
  to conceal its true identity when using PEM or other Internet services that depend
  on PKI support. [R1422] Tutorial: PEM designers intended that (a) a CA issuing persona
  certificates would explicitly not be vouching for the identity of the…'
summary_source: IETF RFC 4949
aliases: []
related_terms:
- public-key-infrastructure-pki
- certificate-authority-ca
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> (I) An X.509 certificate issued to a system entity that wishes to use a persona to conceal its true identity when using PEM or other Internet services that depend on PKI support. (See: anonymity.) [R1422]
>
> Tutorial: PEM designers intended that (a) a CA issuing persona certificates would explicitly not be vouching for the identity of the system entity to whom the certificate is issued, (b) such certificates would be issued only by CAs subordinate to a policy CA having a policy stating that purpose (i.e., that would warn relying parties that the "subject" field DN represented only a persona and not a true, vetted user identity), and (c) the CA would not need to maintain records binding the true identity of the subject to the certificate.
>
> However, the PEM designers also intended that a CA issuing persona certificates would establish procedures (d) to enable "the holder of a PERSONA certificate to request that his certificate be revoked" and (e) to ensure that it did not issue the same subject DN to multiple users. The latter condition implies that a persona certificate is not an organizational certificate unless the organization has just one member or representative.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [public-key-infrastructure-pki](public-key-infrastructure-pki.md)
- [certificate-authority-ca](certificate-authority-ca.md)
