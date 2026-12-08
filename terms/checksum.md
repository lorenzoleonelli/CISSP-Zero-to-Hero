---
term: Checksum
slug: checksum
manual_locked: false
summary: 'Per SANS, a value that is computed by a function that is dependent on the
  contents of a data object and is stored or transmitted together with the object,
  for the purpose of detecting changes in the data. Per NIST CSRC (NIST SP 800-128,
  NIST SP 800-128), a value computed on data to detect error or manipulation. Per
  IETF RFC 4949 (Informational / Cross-reference), a value that (a) is computed by
  a function that is dependent on the contents of a data object and (b) is stored
  or transmitted together with the object, for detecting changes in the data. (See:
  cyclic redundancy check, data integrity service, error detection code, hash, keyed
  hash, parity bit, protected checksum.) Tutorial: To gain confidence that a data
  object has not been changed, an entity that later uses the data can independently
  recompute the checksum value and compare the result with the value that was stored
  or transmitted with the object. Computer systems and networks use checksums (and
  other mechanisms) to detect accidental changes in data. However, active wiretapping
  that changes data could also change an accompanying checksum to match the changed
  data. Thus, some checksum functions by themselves are not good countermeasures for
  active attacks. To protect against active attacks, the checksum function needs to
  be well-chosen (see: cryptographic hash), and the checksum result needs to be cryptographically
  protected (see: digital signature, keyed hash).'
aliases: []
related_terms:
- cyclic-redundancy-check-crc
- data-integrity-service
- error-detection-code
- keyed-hash
- parity-bit
- protected-checksum
- cryptographic-hash
- value
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-128, NIST SP 800-128)
  url: https://csrc.nist.gov/glossary/term/checksum
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 5, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/checksum
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-12 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/checksum
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8202)
  url: https://csrc.nist.gov/glossary/term/checksum
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a value that is computed by a function that is dependent on the contents of a data object and is stored or transmitted together with the object, for the purpose of detecting changes in the data. Per NIST CSRC (NIST SP 800-128, NIST SP 800-128), a value computed on data to detect error or manipulation. Per IETF RFC 4949 (Informational / Cross-reference), a value that (a) is computed by a function that is dependent on the contents of a data object and (b) is stored or transmitted together with the object, for detecting changes in the data. (See: cyclic redundancy check, data integrity service, error detection code, hash, keyed hash, parity bit, protected checksum.) Tutorial: To gain confidence that a data object has not been changed, an entity that later uses the data can independently recompute the checksum value and compare the result with the value that was stored or transmitted with the object. Computer systems and networks use checksums (and other mechanisms) to detect accidental changes in data. However, active wiretapping that changes data could also change an accompanying checksum to match the changed data. Thus, some checksum functions by themselves are not good countermeasures for active attacks. To protect against active attacks, the checksum function needs to be well-chosen (see: cryptographic hash), and the checksum result needs to be cryptographically protected (see: digital signature, keyed hash).

## Authoritative Sources
### SANS — SANS Glossary
> "A value that is computed by a function that is dependent on the contents of a data object and is stored or transmitted together with the object, for the purpose of detecting changes in the data."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-128, NIST SP 800-128)
> "A value computed on data to detect error or manipulation."
> Link: https://csrc.nist.gov/glossary/term/checksum

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, NIST SP 800-53 Rev. 5, CNSSI 4009-2022)
> "A value that (a) is computed by a function that is dependent on the contents of a data object and (b) is stored or transmitted together with the object, for detecting changes in the data."
> Link: https://csrc.nist.gov/glossary/term/checksum

### NIST CSRC — NIST CSRC (NIST SP 800-12 Rev. 1)
> "A value that (a) is computed by a function that is dependent on the content of a data object and (b) is stored or transmitted together with the object, for detecting changes in the data"
> Link: https://csrc.nist.gov/glossary/term/checksum

### NIST CSRC — NIST CSRC (NISTIR 8202)
> "Value computed on data to detect error or manipulation."
> Link: https://csrc.nist.gov/glossary/term/checksum

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A value that (a) is computed by a function that is dependent on the contents of a data object and (b) is stored or transmitted together with the object, for detecting changes in the data. (See: cyclic redundancy check, data integrity service, error detection code, hash, keyed hash, parity bit, protected checksum.) Tutorial: To gain confidence that a data object has not been changed, an entity that later uses the data can independently recompute the checksum value and compare the result with the value that was stored or transmitted with the object. Computer systems and networks use checksums (and other mechanisms) to detect accidental changes in data. However, active wiretapping that changes data could also change an accompanying checksum to match the changed data. Thus, some checksum functions by themselves are not good countermeasures for active attacks. To protect against active attacks, the checksum function needs to be well-chosen (see: cryptographic hash), and the checksum result needs to be cryptographically protected (see: digital signature, keyed hash)."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [cyclic-redundancy-check-crc](cyclic-redundancy-check-crc.md)
- [data-integrity-service](data-integrity-service.md)
- [error-detection-code](error-detection-code.md)
- [keyed-hash](keyed-hash.md)
- [parity-bit](parity-bit.md)
- [protected-checksum](protected-checksum.md)
- [cryptographic-hash](cryptographic-hash.md)
- [value](value.md)
