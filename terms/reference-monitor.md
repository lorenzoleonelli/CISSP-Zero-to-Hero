---
term: reference monitor
slug: reference-monitor
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-33), the security engineering term for IT functionality
  that (1) controls all access, (2) cannot be by-passed, (3) is tamper-resistant,
  and (4) provides confidence that the other three items are true. Per IETF RFC 4949
  (Informational / Cross-reference), "An access control concept that refers to an
  abstract machine that mediates all accesses to objects by subjects." [NCS04] (See:
  security kernel.) Tutorial: This concept was described in the Anderson report. A
  reference monitor should be (a) complete (i.e., it mediates every access), (b) isolated
  (i.e., it cannot be modified by other system entities), and (c) verifiable (i.e.,
  small enough to be subjected to analysis and tests to ensure that it is correct).'
aliases: []
related_terms:
- security-kernel
- negative-control-security
- controls
- access
- tamper
- reference
- access-control
- anderson-report
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-33)
  url: https://csrc.nist.gov/glossary/term/reference_monitor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/reference_monitor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/reference_monitor
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-33), the security engineering term for IT functionality that (1) controls all access, (2) cannot be by-passed, (3) is tamper-resistant, and (4) provides confidence that the other three items are true. Per IETF RFC 4949 (Informational / Cross-reference), "An access control concept that refers to an abstract machine that mediates all accesses to objects by subjects." [NCS04] (See: security kernel.) Tutorial: This concept was described in the Anderson report. A reference monitor should be (a) complete (i.e., it mediates every access), (b) isolated (i.e., it cannot be modified by other system entities), and (c) verifiable (i.e., small enough to be subjected to analysis and tests to ensure that it is correct).

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-33)
> "The security engineering term for IT functionality that (1) controls all access, (2) cannot be by-passed, (3) is tamper-resistant, and (4) provides confidence that the other three items are true."
> Link: https://csrc.nist.gov/glossary/term/reference_monitor

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 4)
> "A set of design requirements on a reference validation mechanism which as key component of an operating system, enforces an access control policy over all subjects and objects. A reference validation mechanism must be: (i) always invoked (i.e., complete mediation); (ii) tamperproof; and (iii) small enough to be subject to analysis and tests, the completeness of which can be assured (i.e., verifiable)."
> Link: https://csrc.nist.gov/glossary/term/reference_monitor

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 5)
> "A set of design requirements on a reference validation mechanism that, as a key component of an operating system, enforces an access control policy over all subjects and objects. A reference validation mechanism is always invoked (i.e., complete mediation), tamperproof, and small enough to be subject to analysis and tests, the completeness of which can be assured (i.e., verifiable)."
> Link: https://csrc.nist.gov/glossary/term/reference_monitor

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> ""An access control concept that refers to an abstract machine that mediates all accesses to objects by subjects." [NCS04] (See: security kernel.) Tutorial: This concept was described in the Anderson report. A reference monitor should be (a) complete (i.e., it mediates every access), (b) isolated (i.e., it cannot be modified by other system entities), and (c) verifiable (i.e., small enough to be subjected to analysis and tests to ensure that it is correct)."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [security-kernel](security-kernel.md)
- [negative-control-security](negative-control-security.md)
- [controls](controls.md)
- [access](access.md)
- [tamper](tamper.md)
- [reference](reference.md)
- [access-control](access-control.md)
- [anderson-report](anderson-report.md)
