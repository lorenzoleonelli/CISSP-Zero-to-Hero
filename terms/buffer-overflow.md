---
term: Buffer Overflow
slug: buffer-overflow
manual_locked: false
summary: 'Per SANS, a buffer overflow occurs when a program or process tries to store
  more data in a buffer (temporary data storage area) than it was intended to hold.
  Since buffers are created to contain a finite amount of data, the extra information
  - which has to go somewhere - can overflow into adjacent buffers, corrupting or
  overwriting the valid data held in them. Per IETF RFC 4949 (Informational / Cross-reference),
  any attack technique that exploits a vulnerability resulting from computer software
  or hardware that does not check for exceeding the bounds of a storage area when
  data is written into a sequence of storage locations beginning in that area. Tutorial:
  By causing a normal system operation to write data beyond the bounds of a storage
  area, the attacker seeks to either disrupt system operation or cause the system
  to execute malicious software inserted by the attacker.'
aliases: []
related_terms:
- process
- information
- reference
- attack
- technique
- vulnerability
- computer
- software
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a buffer overflow occurs when a program or process tries to store more data in a buffer (temporary data storage area) than it was intended to hold. Since buffers are created to contain a finite amount of data, the extra information - which has to go somewhere - can overflow into adjacent buffers, corrupting or overwriting the valid data held in them. Per IETF RFC 4949 (Informational / Cross-reference), any attack technique that exploits a vulnerability resulting from computer software or hardware that does not check for exceeding the bounds of a storage area when data is written into a sequence of storage locations beginning in that area. Tutorial: By causing a normal system operation to write data beyond the bounds of a storage area, the attacker seeks to either disrupt system operation or cause the system to execute malicious software inserted by the attacker.

## Authoritative Sources
### SANS — SANS Glossary
> "A buffer overflow occurs when a program or process tries to store more data in a buffer (temporary data storage area) than it was intended to hold. Since buffers are created to contain a finite amount of data, the extra information - which has to go somewhere - can overflow into adjacent buffers, corrupting or overwriting the valid data held in them."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "Any attack technique that exploits a vulnerability resulting from computer software or hardware that does not check for exceeding the bounds of a storage area when data is written into a sequence of storage locations beginning in that area. Tutorial: By causing a normal system operation to write data beyond the bounds of a storage area, the attacker seeks to either disrupt system operation or cause the system to execute malicious software inserted by the attacker."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [process](process.md)
- [information](information.md)
- [reference](reference.md)
- [attack](attack.md)
- [technique](technique.md)
- [vulnerability](vulnerability.md)
- [computer](computer.md)
- [software](software.md)
