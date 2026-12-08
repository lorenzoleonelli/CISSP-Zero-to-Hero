---
term: root, root CA
slug: root-root-ca
manual_locked: false
summary: 'Per IETF RFC 4949, 1. (I) /PKI/ A CA that is directly trusted by an end
  entity. (See: trust anchor, trusted CA.) 2. (I) /hierarchical PKI/ The CA that is
  the highest level (most trusted) CA in a certification hierarchy; i.e., the authority
  upon whose public key all certificate users base their validation of certificates,
  CRLs, certification paths, and other constructs. (See: top CA.) Tutorial: The root
  CA in a certification hierarchy issues public- key certificates to one or more additional
  CAs that form the second-highest level. Each of these CAs may issue certificates
  to more CAs at the third-highest level, and so on. To initialize operation of a
  hierarchical PKI, the root''s initial public key is securely distributed to all
  certificate users in a way that does not depend on the PKI''s certification relationships,
  i.e., by an out-of-band procedure. The root''s public key may be distributed simply
  as a numerical value, but typically is distributed in a self-signed certificate
  in which the root is the subject. The root''s certificate is signed by the root
  itself because there is no higher authority in a certification hierarchy. The root''s
  certificate is then the first certificate in every certification path. 3. (I) /DNS/
  The base of the tree structure that defines the name space for the Internet DNS.
  (See: domain name.) 4. (O) /MISSI/ A name previously used for a MISSI policy creation
  authority, which is not a root as defined above for general usage, but is a CA at
  the second level of the MISSI hierarchy, immediately subordinate to a MISSI policy
  approving authority. 5. (O) /UNIX/ A user account (a.k.a. "superuser") that has
  all privileges (including all security-related privileges) and thus can manage the
  system and its other user accounts.'
aliases: []
related_terms:
- trust-anchor
- trusted-ca
- top-ca
- domain-name
- trusted
- end-entity
- hierarchical-pki
- certification-hierarchy
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949, 1. (I) /PKI/ A CA that is directly trusted by an end entity. (See: trust anchor, trusted CA.) 2. (I) /hierarchical PKI/ The CA that is the highest level (most trusted) CA in a certification hierarchy; i.e., the authority upon whose public key all certificate users base their validation of certificates, CRLs, certification paths, and other constructs. (See: top CA.) Tutorial: The root CA in a certification hierarchy issues public- key certificates to one or more additional CAs that form the second-highest level. Each of these CAs may issue certificates to more CAs at the third-highest level, and so on. To initialize operation of a hierarchical PKI, the root's initial public key is securely distributed to all certificate users in a way that does not depend on the PKI's certification relationships, i.e., by an out-of-band procedure. The root's public key may be distributed simply as a numerical value, but typically is distributed in a self-signed certificate in which the root is the subject. The root's certificate is signed by the root itself because there is no higher authority in a certification hierarchy. The root's certificate is then the first certificate in every certification path. 3. (I) /DNS/ The base of the tree structure that defines the name space for the Internet DNS. (See: domain name.) 4. (O) /MISSI/ A name previously used for a MISSI policy creation authority, which is not a root as defined above for general usage, but is a CA at the second level of the MISSI hierarchy, immediately subordinate to a MISSI policy approving authority. 5. (O) /UNIX/ A user account (a.k.a. "superuser") that has all privileges (including all security-related privileges) and thus can manage the system and its other user accounts.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949
> "1. (I) /PKI/ A CA that is directly trusted by an end entity. (See: trust anchor, trusted CA.) 2. (I) /hierarchical PKI/ The CA that is the highest level (most trusted) CA in a certification hierarchy; i.e., the authority upon whose public key all certificate users base their validation of certificates, CRLs, certification paths, and other constructs. (See: top CA.) Tutorial: The root CA in a certification hierarchy issues public- key certificates to one or more additional CAs that form the second-highest level. Each of these CAs may issue certificates to more CAs at the third-highest level, and so on. To initialize operation of a hierarchical PKI, the root's initial public key is securely distributed to all certificate users in a way that does not depend on the PKI's certification relationships, i.e., by an out-of-band procedure. The root's public key may be distributed simply as a numerical value, but typically is distributed in a self-signed certificate in which the root is the subject. The root's certificate is signed by the root itself because there is no higher authority in a certification hierarchy. The root's certificate is then the first certificate in every certification path. 3. (I) /DNS/ The base of the tree structure that defines the name space for the Internet DNS. (See: domain name.) 4. (O) /MISSI/ A name previously used for a MISSI policy creation authority, which is not a root as defined above for general usage, but is a CA at the second level of the MISSI hierarchy, immediately subordinate to a MISSI policy approving authority. 5. (O) /UNIX/ A user account (a.k.a. "superuser") that has all privileges (including all security-related privileges) and thus can manage the system and its other user accounts."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [trust-anchor](trust-anchor.md)
- [trusted-ca](trusted-ca.md)
- [top-ca](top-ca.md)
- [domain-name](domain-name.md)
- [trusted](trusted.md)
- [end-entity](end-entity.md)
- [hierarchical-pki](hierarchical-pki.md)
- [certification-hierarchy](certification-hierarchy.md)
