---
term: Authentication Key
slug: authentication-key
manual_locked: false
summary: A private or symmetric key used by an authenticator to generate the authenticator
  output.
summary_source: NIST CSRC (NIST SP 800-63-4)
aliases: []
related_terms:
- symmetric-key
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4)
  url: https://csrc.nist.gov/glossary/term/authentication_key
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-81-2)
  url: https://csrc.nist.gov/glossary/term/authentication_key
---

### NIST CSRC — NIST CSRC (NIST SP 800-63-4)
> "A private or symmetric key used by an authenticator to generate the authenticator output."
> Link: https://csrc.nist.gov/glossary/term/authentication_key

### NIST CSRC — NIST CSRC (NIST SP 800-81-2)
> "A public key that a DNSSEC-aware resolver has verified and can therefore use to authenticate data. A DNSSEC-aware resolver can obtain authentication keys in three ways. First, the resolver generally is configured to know about at least one public key; this configured data usually is either the public key itself or a hash of the public key as found in the DS RR (see “trust anchor”). Second, the resolver may use an authenticated public key to verify a DS RR and the DNSKEY RR to which the DS RR refers. Third, the resolver may be able to determine that a new public key has been signed by the private key corresponding to another public key that the resolver has verified. Note that the resolver must always be guided by local policy in deciding whether to authenticate a new public key, even if the local policy is simply to authenticate any new public key for which the resolver is able verify the signature."
> Link: https://csrc.nist.gov/glossary/term/authentication_key

## Related Terms
- [symmetric-key](symmetric-key.md)
