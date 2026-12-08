---
term: Registration authority (RA)
slug: registration-authority-ra
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-57 Part 2 Rev.1), a trusted entity that establishes
  and vouches for the identity and authorization of a certificate applicant on behalf
  of some authority (e.g., a CA). Per IETF RFC 4949, 1. (I) An optional PKI entity
  (separate from the CAs) that does not sign either digital certificates or CRLs but
  has responsibility for recording or verifying some or all of the information (particularly
  the identities of subjects) needed by a CA to issue certificates and CRLs and to
  perform other certificate management functions. (See: ORA, registration.) 2. (I)
  /PKIX/ An optional PKI component, separate from the CA(s). The functions that the
  RA performs will vary from case to case but may include identity authentication
  and name assignment, key generation and archiving of key pairs, token distribution,
  and revocation reporting. [R4210] Tutorial: Sometimes, a CA may perform all certificate
  management functions for all end users for which the CA signs certificates. Other
  times, such as in a large or geographically dispersed community, it may be necessary
  or desirable to offload secondary CA functions and delegate them to an assistant,
  while the CA retains the primary functions (signing certificates and CRLs). The
  tasks that are delegated to an RA by a CA may include personal authentication, name
  assignment, token distribution, revocation reporting, key generation, and archiving.
  An RA is an optional PKI entity, separate from the CA, that is assigned secondary
  functions. The duties assigned to RAs vary from case to case but may include the
  following: - Verifying a subject''s identity, i.e., performing personal authentication
  functions. - Assigning a name to a subject. (See: distinguished name.) - Verifying
  that a subject is entitled to have the attributes requested for a certificate. -
  Verifying that a subject possesses the private key that matches the public key requested
  for a certificate. - Performing functions beyond mere registration, such as generating
  key pairs, distributing tokens, handling revocation reports, and archiving data.
  (Such functions may be assigned to a PKI component that is separate from both the
  CA and the RA.) 3. (O) /SET/ "An independent third-party organization that processes
  payment card applications for multiple payment card brands and forwards applications
  to the appropriate financial institutions." [SET2].'
aliases:
- Registration authority
- RA
related_terms:
- ora
- registration
- distinguished-name-dn
- trusted
- entity
- identity
- authorization
- certificate
review_status: sourced_draft
review_reasons: []
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/registration_authority_ra
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/registration_authority_ra
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-57 Part 2 Rev.1), a trusted entity that establishes and vouches for the identity and authorization of a certificate applicant on behalf of some authority (e.g., a CA). Per IETF RFC 4949, 1. (I) An optional PKI entity (separate from the CAs) that does not sign either digital certificates or CRLs but has responsibility for recording or verifying some or all of the information (particularly the identities of subjects) needed by a CA to issue certificates and CRLs and to perform other certificate management functions. (See: ORA, registration.) 2. (I) /PKIX/ An optional PKI component, separate from the CA(s). The functions that the RA performs will vary from case to case but may include identity authentication and name assignment, key generation and archiving of key pairs, token distribution, and revocation reporting. [R4210] Tutorial: Sometimes, a CA may perform all certificate management functions for all end users for which the CA signs certificates. Other times, such as in a large or geographically dispersed community, it may be necessary or desirable to offload secondary CA functions and delegate them to an assistant, while the CA retains the primary functions (signing certificates and CRLs). The tasks that are delegated to an RA by a CA may include personal authentication, name assignment, token distribution, revocation reporting, key generation, and archiving. An RA is an optional PKI entity, separate from the CA, that is assigned secondary functions. The duties assigned to RAs vary from case to case but may include the following: - Verifying a subject's identity, i.e., performing personal authentication functions. - Assigning a name to a subject. (See: distinguished name.) - Verifying that a subject is entitled to have the attributes requested for a certificate. - Verifying that a subject possesses the private key that matches the public key requested for a certificate. - Performing functions beyond mere registration, such as generating key pairs, distributing tokens, handling revocation reports, and archiving data. (Such functions may be assigned to a PKI component that is separate from both the CA and the RA.) 3. (O) /SET/ "An independent third-party organization that processes payment card applications for multiple payment card brands and forwards applications to the appropriate financial institutions." [SET2].

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "A trusted entity that establishes and vouches for the identity and authorization of a certificate applicant on behalf of some authority (e.g., a CA)."
> Link: https://csrc.nist.gov/glossary/term/registration_authority_ra

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) An optional PKI entity (separate from the CAs) that does not sign either digital certificates or CRLs but has responsibility for recording or verifying some or all of the information (particularly the identities of subjects) needed by a CA to issue certificates and CRLs and to perform other certificate management functions. (See: ORA, registration.) 2. (I) /PKIX/ An optional PKI component, separate from the CA(s). The functions that the RA performs will vary from case to case but may include identity authentication and name assignment, key generation and archiving of key pairs, token distribution, and revocation reporting. [R4210] Tutorial: Sometimes, a CA may perform all certificate management functions for all end users for which the CA signs certificates. Other times, such as in a large or geographically dispersed community, it may be necessary or desirable to offload secondary CA functions and delegate them to an assistant, while the CA retains the primary functions (signing certificates and CRLs). The tasks that are delegated to an RA by a CA may include personal authentication, name assignment, token distribution, revocation reporting, key generation, and archiving. An RA is an optional PKI entity, separate from the CA, that is assigned secondary functions. The duties assigned to RAs vary from case to case but may include the following: - Verifying a subject's identity, i.e., performing personal authentication functions. - Assigning a name to a subject. (See: distinguished name.) - Verifying that a subject is entitled to have the attributes requested for a certificate. - Verifying that a subject possesses the private key that matches the public key requested for a certificate. - Performing functions beyond mere registration, such as generating key pairs, distributing tokens, handling revocation reports, and archiving data. (Such functions may be assigned to a PKI component that is separate from both the CA and the RA.) 3. (O) /SET/ "An independent third-party organization that processes payment card applications for multiple payment card brands and forwards applications to the appropriate financial institutions." [SET2]"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "A trusted entity that establishes and vouches for the identity and authorization of a certificate applicant on behalf of some authority (e.g., a CA)."
> Link: https://csrc.nist.gov/glossary/term/registration_authority_ra

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) An optional PKI entity (separate from the CAs) that does not sign either digital certificates or CRLs but has responsibility for recording or verifying some or all of the information (particularly the identities of subjects) needed by a CA to issue certificates and CRLs and to perform other certificate management functions. (See: ORA, registration.) 2. (I) /PKIX/ An optional PKI component, separate from the CA(s). The functions that the RA performs will vary from case to case but may include identity authentication and name assignment, key generation and archiving of key pairs, token distribution, and revocation reporting. [R4210] Tutorial: Sometimes, a CA may perform all certificate management functions for all end users for which the CA signs certificates. Other times, such as in a large or geographically dispersed community, it may be necessary or desirable to offload secondary CA functions and delegate them to an assistant, while the CA retains the primary functions (signing certificates and CRLs). The tasks that are delegated to an RA by a CA may include personal authentication, name assignment, token distribution, revocation reporting, key generation, and archiving. An RA is an optional PKI entity, separate from the CA, that is assigned secondary functions. The duties assigned to RAs vary from case to case but may include the following: - Verifying a subject's identity, i.e., performing personal authentication functions. - Assigning a name to a subject. (See: distinguished name.) - Verifying that a subject is entitled to have the attributes requested for a certificate. - Verifying that a subject possesses the private key that matches the public key requested for a certificate. - Performing functions beyond mere registration, such as generating key pairs, distributing tokens, handling revocation reports, and archiving data. (Such functions may be assigned to a PKI component that is separate from both the CA and the RA.) 3. (O) /SET/ "An independent third-party organization that processes payment card applications for multiple payment card brands and forwards applications to the appropriate financial institutions." [SET2]"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [ora](ora.md)
- [registration](registration.md)
- [distinguished-name-dn](distinguished-name-dn.md)
- [trusted](trusted.md)
- [entity](entity.md)
- [identity](identity.md)
- [authorization](authorization.md)
- [certificate](certificate.md)
