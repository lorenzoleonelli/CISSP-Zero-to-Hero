---
term: Buffer Overflow (BOF)
slug: buffer-overflow
summary: A condition at an interface under which more input can be placed into a buffer
  or data holding area than the capacity allocated, overwriting other information.
  Adversaries exploit such a condition to crash a system or to insert specially crafted
  code that allows them to gain control of the system.
summary_source: NIST CSRC (NIST SP 800-82 Rev. 2, NIST SP 800-82r3)
aliases:
- BOF
related_terms: []
review_status: sourced
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-82 Rev. 2, NIST SP 800-82r3)
  url: https://csrc.nist.gov/glossary/term/bof
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-28 Version 2)
  url: https://csrc.nist.gov/glossary/term/bof
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

### NIST CSRC — NIST CSRC (NIST SP 800-82 Rev. 2, NIST SP 800-82r3)
> A condition at an interface under which more input can be placed into a buffer or data holding area than the capacity allocated, overwriting other information. Adversaries exploit such a condition to crash a system or to insert specially crafted code that allows them to gain control of the system.
> Link: https://csrc.nist.gov/glossary/term/bof

### NIST CSRC — NIST CSRC (NIST SP 800-28 Version 2)
> A condition at an interface under which more input can be placed into a buffer or data holding area than the intended capacity allocated (due to insecure or unbound allocation parameters), which overwrites other information. Attackers exploit such a condition to crash a system or to insert specially crafted code that allows them to gain control of the system.
> Link: https://csrc.nist.gov/glossary/term/bof

### IETF RFC 4949 — IETF RFC 4949
> (I) Any attack technique that exploits a vulnerability resulting from computer software or hardware that does not check for exceeding the bounds of a storage area when data is written into a sequence of storage locations beginning in that area.
>
> Tutorial: By causing a normal system operation to write data beyond the bounds of a storage area, the attacker seeks to either disrupt system operation or cause the system to execute malicious software inserted by the attacker.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### SANS — SANS Glossary
> A buffer overflow occurs when a program or process tries to store more data in a buffer (temporary data storage area) than it was intended to hold. Since buffers are created to contain a finite amount of data, the extra information - which has to go somewhere - can overflow into adjacent buffers, corrupting or overwriting the valid data held in them.
> Link: https://www.sans.org/security-resources/glossary-of-terms
