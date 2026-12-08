---
term: salt
slug: salt
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-56C Rev. 2), as used in this Recommendation,
  a byte string (which may be secret or non-secret) that is used as a MAC key by either:
  1) a MAC-based auxiliary function H employed in one-step key derivation or 2) a
  MAC employed in the randomness-extraction step during two-step key derivation. Per
  IETF RFC 4949 (Informational / Cross-reference), a data value used to vary the results
  of a computation in a security mechanism, so that an exposed computational result
  from one instance of applying the mechanism cannot be reused by an attacker in another
  instance. (Compare: initialization value.) Example: A password-based access control
  mechanism might protect against capture or accidental disclosure of its password
  file by applying a one-way encryption algorithm to passwords before storing them
  in the file. To increase the difficulty of off-line, dictionary attacks that match
  encrypted values of potential passwords against a copy of the password file, the
  mechanism can concatenate each password with its own random salt value before applying
  the one-way function.'
aliases: []
related_terms:
- initialization-value-iv
- recommendation
- byte-string
- secret
- mac-key
- communicate-p-function
- key-derivation
- reference
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56C Rev. 2)
  url: https://csrc.nist.gov/glossary/term/salt
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4)
  url: https://csrc.nist.gov/glossary/term/salt
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-106)
  url: https://csrc.nist.gov/glossary/term/salt
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56C)
  url: https://csrc.nist.gov/glossary/term/salt
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/salt
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/salt
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-133 Rev. 2)
  url: https://csrc.nist.gov/glossary/term/salt
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-56C Rev. 2), as used in this Recommendation, a byte string (which may be secret or non-secret) that is used as a MAC key by either: 1) a MAC-based auxiliary function H employed in one-step key derivation or 2) a MAC employed in the randomness-extraction step during two-step key derivation. Per IETF RFC 4949 (Informational / Cross-reference), a data value used to vary the results of a computation in a security mechanism, so that an exposed computational result from one instance of applying the mechanism cannot be reused by an attacker in another instance. (Compare: initialization value.) Example: A password-based access control mechanism might protect against capture or accidental disclosure of its password file by applying a one-way encryption algorithm to passwords before storing them in the file. To increase the difficulty of off-line, dictionary attacks that match encrypted values of potential passwords against a copy of the password file, the mechanism can concatenate each password with its own random salt value before applying the one-way function.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-56C Rev. 2)
> "As used in this Recommendation, a byte string (which may be secret or non-secret) that is used as a MAC key by either: 1) a MAC-based auxiliary function H employed in one-step key derivation or 2) a MAC employed in the randomness-extraction step during two-step key derivation."
> Link: https://csrc.nist.gov/glossary/term/salt

### NIST CSRC — NIST CSRC (NIST SP 800-63-4)
> "A non-secret value used in a cryptographic process, usually to ensure that the results of computations for one instance cannot be reused by an attacker."
> Link: https://csrc.nist.gov/glossary/term/salt

### NIST CSRC — NIST CSRC (NIST SP 800-106)
> "A bit string generated during digital signature generation using the RSA Signature Scheme with Appendix - Probabilistic Signature Scheme (RSASSA-PSS RSA)."
> Link: https://csrc.nist.gov/glossary/term/salt

### NIST CSRC — NIST CSRC (NIST SP 800-56C)
> "A byte string that is used as an input in the randomness extraction step specified in Section 5."
> Link: https://csrc.nist.gov/glossary/term/salt

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "A non-secret value used in a cryptographic process, usually to ensure that the results of computations for one instance cannot be reused by an attacker."
> Link: https://csrc.nist.gov/glossary/term/salt

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, NIST SP 800-63-2)
> "A non-secret value that is used in a cryptographic process, usually to ensure that the results of computations for one instance cannot be reused by an attacker."
> Link: https://csrc.nist.gov/glossary/term/salt

### NIST CSRC — NIST CSRC (NIST SP 800-133 Rev. 2)
> "As used in this Recommendation, a byte string (which may be secret or non-secret) that is used as a MAC key."
> Link: https://csrc.nist.gov/glossary/term/salt

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A data value used to vary the results of a computation in a security mechanism, so that an exposed computational result from one instance of applying the mechanism cannot be reused by an attacker in another instance. (Compare: initialization value.) Example: A password-based access control mechanism might protect against capture or accidental disclosure of its password file by applying a one-way encryption algorithm to passwords before storing them in the file. To increase the difficulty of off-line, dictionary attacks that match encrypted values of potential passwords against a copy of the password file, the mechanism can concatenate each password with its own random salt value before applying the one-way function."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [initialization-value-iv](initialization-value-iv.md)
- [recommendation](recommendation.md)
- [byte-string](byte-string.md)
- [secret](secret.md)
- [mac-key](mac-key.md)
- [communicate-p-function](communicate-p-function.md)
- [key-derivation](key-derivation.md)
- [reference](reference.md)
