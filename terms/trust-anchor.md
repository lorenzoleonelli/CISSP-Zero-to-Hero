---
term: Trust Anchor
slug: trust-anchor
summary: A public or symmetric key that is trusted because it is built directly into
  hardware or software or securely provisioned via out-of-band means rather than because
  it is vouched for by another trusted entity (e.g., in a public-key certificate).
  A trust anchor may have name or policy constraints that limit its scope.
summary_source: NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
aliases:
- TA
related_terms:
- symmetric-key
- public-key
review_status: sourced
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/ta
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/ta
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-81-2)
  url: https://csrc.nist.gov/glossary/term/ta
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-152)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
---

### NIST CSRC — NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
> A public or symmetric key that is trusted because it is built directly into hardware or software or securely provisioned via out-of-band means rather than because it is vouched for by another trusted entity (e.g., in a public-key certificate). A trust anchor may have name or policy constraints that limit its scope.
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> A public or symmetric key that is trusted because it is directly built into hardware or software, or securely provisioned via out-of-band means, rather than because it is vouched for by another trusted entity (e.g. in a public key certificate). A trust anchor may have name or policy constraints limiting its scope.
> Link: https://csrc.nist.gov/glossary/term/ta

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> A public or symmetric key that is trusted because it is directly built into hardware or software, or securely provisioned via out-of-band means, rather than because it is vouched for by another trusted entity (e.g. in a public key certificate).
> Link: https://csrc.nist.gov/glossary/term/ta

### NIST CSRC — NIST CSRC (CNSSI 4009-2015)
> An established point of trust (usually based on the authority of some person, office, or organization) from which an entity begins the validation of an authorized process or authorized (signed) package. A "trust anchor" is sometimes defined as just a public key used for different purposes (e.g., validating a certification authority (CA), validating a signed software package or key, validating the process (or person) loading the signed software or key).
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-81-2)
> A configured DNSKEY RR or DS RR hash of a DNSKEY RR. A validating DNSSEC-aware resolver uses this public key or hash as a starting point for building the authentication chain to a signed DNS response. In general, a validating resolver will need to obtain the initial values of its trust anchors via some secure or trusted means outside the DNS protocol. The presence of a trust anchor also implies that the resolver should expect the zone to which the trust anchor points to be signed. This is sometimes referred to as a “secure entry point.”
> Link: https://csrc.nist.gov/glossary/term/ta

### NIST CSRC — NIST CSRC (NIST SP 800-152)
> A CA with one or more trusted certificates containing public keys that exist at the base of a tree of trust or as the strongest link in a chain of trust and upon which a Public Key Infrastructure is constructed. 
> “Trust anchor” also refers to the certificate of this CA.
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

## Related Terms
- [symmetric-key](symmetric-key.md)
- [public-key](public-key.md)
