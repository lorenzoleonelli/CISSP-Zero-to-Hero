---
term: Trust
slug: trust
manual_locked: false
summary: 'Per SANS, trust determine which permissions and what actions other systems
  or users can perform on remote machines. Per NIST CSRC (NIST SP 800-160v1r1), a
  belief that an entity meets certain expectations and therefore, can be relied upon.
  Per IETF RFC 4949, 1. (I) /information system/ A feeling of certainty (sometimes
  based on inconclusive evidence) either (a) that the system will not fail or (b)
  that the system meets its specifications (i.e., the system does what it claims to
  do and does not perform unwanted functions). (See: trust level, trusted system,
  trustworthy system. Compare: assurance.) Tutorial: Components of a system can be
  grouped into three classes of trust [Gass]: - "Trusted": The component is responsible
  for enforcing security policy on other components; the system''s security depends
  on flawless operation of the component. (See: trusted process.) - "Benign": The
  component is not responsible for enforcing security policy, but it has sensitive
  authorizations. It must be trusted not to intentionally violate security policy,
  but security violations are assumed to be accidental and not likely to affect overall
  system security. - "Untrusted": The component is of unknown or suspicious provenance
  and must be treated as deliberately malicious. (See: malicious logic.) 2. (I) /PKI/
  A relationship between a certificate user and a CA in which the user acts according
  to the assumption that the CA creates only valid digital certificates. Tutorial:
  "Generally, an entity is said to ''trust'' a second entity when the first entity
  makes the assumption that the second entity will behave exactly as the first entity
  expects. This trust may apply only for some specific function. The key role of trust
  in [X.509] is to describe the relationship between an entity [i.e., a certificate
  user] and a [CA]; an entity shall be certain that it can trust the CA to create
  only valid and reliable certificates." [X509].'
aliases: []
related_terms:
- trust-level
- trusted-system
- trustworthy-system
- assurance
- trusted-process
- malicious-logic
- permissions
- entity
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-160v1r1)
  url: https://csrc.nist.gov/glossary/term/trust
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/trust
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-161, NISTIR 7622, NIST SP 800-161r1-upd1, NISTIR 8320B)
  url: https://csrc.nist.gov/glossary/term/trust
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-152)
  url: https://csrc.nist.gov/glossary/term/trust
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8011 Vol. 1)
  url: https://csrc.nist.gov/glossary/term/trust
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8011 Vol. 1)
  url: https://csrc.nist.gov/glossary/term/trust
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8320A)
  url: https://csrc.nist.gov/glossary/term/trust
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, trust determine which permissions and what actions other systems or users can perform on remote machines. Per NIST CSRC (NIST SP 800-160v1r1), a belief that an entity meets certain expectations and therefore, can be relied upon. Per IETF RFC 4949, 1. (I) /information system/ A feeling of certainty (sometimes based on inconclusive evidence) either (a) that the system will not fail or (b) that the system meets its specifications (i.e., the system does what it claims to do and does not perform unwanted functions). (See: trust level, trusted system, trustworthy system. Compare: assurance.) Tutorial: Components of a system can be grouped into three classes of trust [Gass]: - "Trusted": The component is responsible for enforcing security policy on other components; the system's security depends on flawless operation of the component. (See: trusted process.) - "Benign": The component is not responsible for enforcing security policy, but it has sensitive authorizations. It must be trusted not to intentionally violate security policy, but security violations are assumed to be accidental and not likely to affect overall system security. - "Untrusted": The component is of unknown or suspicious provenance and must be treated as deliberately malicious. (See: malicious logic.) 2. (I) /PKI/ A relationship between a certificate user and a CA in which the user acts according to the assumption that the CA creates only valid digital certificates. Tutorial: "Generally, an entity is said to 'trust' a second entity when the first entity makes the assumption that the second entity will behave exactly as the first entity expects. This trust may apply only for some specific function. The key role of trust in [X.509] is to describe the relationship between an entity [i.e., a certificate user] and a [CA]; an entity shall be certain that it can trust the CA to create only valid and reliable certificates." [X509].

## Authoritative Sources
### SANS — SANS Glossary
> "Trust determine which permissions and what actions other systems or users can perform on remote machines."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-160v1r1)
> "A belief that an entity meets certain expectations and therefore, can be relied upon."
> Link: https://csrc.nist.gov/glossary/term/trust

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> "The willingness to take actions expecting beneficial outcomes, based on assertions by other parties."
> Link: https://csrc.nist.gov/glossary/term/trust

### NIST CSRC — NIST CSRC (NIST SP 800-161, NISTIR 7622, NIST SP 800-161r1-upd1, NISTIR 8320B)
> "The confidence one element has in another, that the second element will behave as expected."
> Link: https://csrc.nist.gov/glossary/term/trust

### NIST CSRC — NIST CSRC (NIST SP 800-152)
> "A characteristic of an entity that indicates its ability to perform certain functions or services correctly, fairly and impartially, along with assurance that the entity and its identifier are genuine."
> Link: https://csrc.nist.gov/glossary/term/trust

### NIST CSRC — NIST CSRC (NISTIR 8011 Vol. 1)
> "An ISCM capability that ensures that untrustworthy persons are prevented from being trusted with network access (to prevent insider attacks)."
> Link: https://csrc.nist.gov/glossary/term/trust

### NIST CSRC — NIST CSRC (NISTIR 8011 Vol. 1)
> "See Capability, Trust Management."
> Link: https://csrc.nist.gov/glossary/term/trust

### NIST CSRC — NIST CSRC (NISTIR 8320A)
> "The confidence one element has in another that the second element will behave as expected."
> Link: https://csrc.nist.gov/glossary/term/trust

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) /information system/ A feeling of certainty (sometimes based on inconclusive evidence) either (a) that the system will not fail or (b) that the system meets its specifications (i.e., the system does what it claims to do and does not perform unwanted functions). (See: trust level, trusted system, trustworthy system. Compare: assurance.) Tutorial: Components of a system can be grouped into three classes of trust [Gass]: - "Trusted": The component is responsible for enforcing security policy on other components; the system's security depends on flawless operation of the component. (See: trusted process.) - "Benign": The component is not responsible for enforcing security policy, but it has sensitive authorizations. It must be trusted not to intentionally violate security policy, but security violations are assumed to be accidental and not likely to affect overall system security. - "Untrusted": The component is of unknown or suspicious provenance and must be treated as deliberately malicious. (See: malicious logic.) 2. (I) /PKI/ A relationship between a certificate user and a CA in which the user acts according to the assumption that the CA creates only valid digital certificates. Tutorial: "Generally, an entity is said to 'trust' a second entity when the first entity makes the assumption that the second entity will behave exactly as the first entity expects. This trust may apply only for some specific function. The key role of trust in [X.509] is to describe the relationship between an entity [i.e., a certificate user] and a [CA]; an entity shall be certain that it can trust the CA to create only valid and reliable certificates." [X509]"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [trust-level](trust-level.md)
- [trusted-system](trusted-system.md)
- [trustworthy-system](trustworthy-system.md)
- [assurance](assurance.md)
- [trusted-process](trusted-process.md)
- [malicious-logic](malicious-logic.md)
- [permissions](permissions.md)
- [entity](entity.md)
