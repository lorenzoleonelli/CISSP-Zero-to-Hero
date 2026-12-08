---
term: lattice
slug: lattice
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), a finite set together
  with a partial ordering on its elements such that for every pair of elements there
  is a least upper bound and a greatest lower bound. Example: A lattice is formed
  by a finite set S of security levels -- i.e., a set S of all ordered pairs (x,c),
  where x is one of a finite set X of hierarchically ordered classification levels
  X(1), non-hierarchical categories C(1),..., C(M) -- together with the "dominate"
  relation. Security level (x,c) is said to "dominate" (x'',c'') if and only if (a)
  x is greater (higher) than or equal to x'' and (b) c includes at least all of the
  elements of c''. (See: dominate, lattice model.) Tutorial: Lattices are used in
  some branches of cryptography, both as a basis for hard computational problems upon
  which cryptographic algorithms can be defined, and also as a basis for attacks on
  cryptographic algorithms.'
aliases: []
related_terms:
- dominate
- lattice-model
- reference
- metadata-bound
- negative-control-security
- classification
- security-level
- cryptography
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), a finite set together with a partial ordering on its elements such that for every pair of elements there is a least upper bound and a greatest lower bound. Example: A lattice is formed by a finite set S of security levels -- i.e., a set S of all ordered pairs (x,c), where x is one of a finite set X of hierarchically ordered classification levels X(1), non-hierarchical categories C(1),..., C(M) -- together with the "dominate" relation. Security level (x,c) is said to "dominate" (x',c') if and only if (a) x is greater (higher) than or equal to x' and (b) c includes at least all of the elements of c'. (See: dominate, lattice model.) Tutorial: Lattices are used in some branches of cryptography, both as a basis for hard computational problems upon which cryptographic algorithms can be defined, and also as a basis for attacks on cryptographic algorithms.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A finite set together with a partial ordering on its elements such that for every pair of elements there is a least upper bound and a greatest lower bound. Example: A lattice is formed by a finite set S of security levels -- i.e., a set S of all ordered pairs (x,c), where x is one of a finite set X of hierarchically ordered classification levels X(1), non-hierarchical categories C(1),..., C(M) -- together with the "dominate" relation. Security level (x,c) is said to "dominate" (x',c') if and only if (a) x is greater (higher) than or equal to x' and (b) c includes at least all of the elements of c'. (See: dominate, lattice model.) Tutorial: Lattices are used in some branches of cryptography, both as a basis for hard computational problems upon which cryptographic algorithms can be defined, and also as a basis for attacks on cryptographic algorithms."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [dominate](dominate.md)
- [lattice-model](lattice-model.md)
- [reference](reference.md)
- [metadata-bound](metadata-bound.md)
- [negative-control-security](negative-control-security.md)
- [classification](classification.md)
- [security-level](security-level.md)
- [cryptography](cryptography.md)
