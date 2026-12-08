---
term: inference control
slug: inference-control
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), protection of data
  confidentiality against inference attack. (See: traffic-flow confidentiality.) Tutorial:
  A database management system containing N records about individuals may be required
  to provide statistical summaries about subsets of the population, while not revealing
  sensitive information about a single individual. An attacker may try to obtain sensitive
  information about an individual by isolating a desired record at the intersection
  of a set of overlapping queries. A system can attempt to prevent this by restricting
  the size and overlap of query sets, distorting responses by rounding or otherwise
  perturbing database values, and limiting queries to random samples. However, these
  techniques may be impractical to implement or use, and no technique is totally effective.
  For example, restricting the minimum size of a query set -- that is, not responding
  to queries for which there are fewer than K or more than N-K records that satisfy
  the query -- usually cannot prevent unauthorized disclosure. An attacker can pad
  small query sets with extra records, and then remove the effect of the extra records.
  The formula for identifying the extra records is called the "tracker". [Denns].'
aliases: []
related_terms:
- traffic-flow-confidentiality-tfc
- reference
- protection
- data-confidentiality
- inference-attack
- backup
- records
- individuals
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), protection of data confidentiality against inference attack. (See: traffic-flow confidentiality.) Tutorial: A database management system containing N records about individuals may be required to provide statistical summaries about subsets of the population, while not revealing sensitive information about a single individual. An attacker may try to obtain sensitive information about an individual by isolating a desired record at the intersection of a set of overlapping queries. A system can attempt to prevent this by restricting the size and overlap of query sets, distorting responses by rounding or otherwise perturbing database values, and limiting queries to random samples. However, these techniques may be impractical to implement or use, and no technique is totally effective. For example, restricting the minimum size of a query set -- that is, not responding to queries for which there are fewer than K or more than N-K records that satisfy the query -- usually cannot prevent unauthorized disclosure. An attacker can pad small query sets with extra records, and then remove the effect of the extra records. The formula for identifying the extra records is called the "tracker". [Denns].

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "Protection of data confidentiality against inference attack. (See: traffic-flow confidentiality.) Tutorial: A database management system containing N records about individuals may be required to provide statistical summaries about subsets of the population, while not revealing sensitive information about a single individual. An attacker may try to obtain sensitive information about an individual by isolating a desired record at the intersection of a set of overlapping queries. A system can attempt to prevent this by restricting the size and overlap of query sets, distorting responses by rounding or otherwise perturbing database values, and limiting queries to random samples. However, these techniques may be impractical to implement or use, and no technique is totally effective. For example, restricting the minimum size of a query set -- that is, not responding to queries for which there are fewer than K or more than N-K records that satisfy the query -- usually cannot prevent unauthorized disclosure. An attacker can pad small query sets with extra records, and then remove the effect of the extra records. The formula for identifying the extra records is called the "tracker". [Denns]"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [traffic-flow-confidentiality-tfc](traffic-flow-confidentiality-tfc.md)
- [reference](reference.md)
- [protection](protection.md)
- [data-confidentiality](data-confidentiality.md)
- [inference-attack](inference-attack.md)
- [backup](backup.md)
- [records](records.md)
- [individuals](individuals.md)
