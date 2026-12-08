---
term: Brewer-Nash model
slug: brewer-nash-model
manual_locked: false
summary: 'Per IETF RFC 4949 (Normative / Defined term), a security model [BN89] to
  enforce the Chinese wall policy. (Compare: Bell-LaPadula model, Clark-Wilson model.)
  Tutorial: All proprietary information in the set of commercial firms F(1), F(2),...,
  F(N) is categorized into mutually exclusive conflict-of-interest classes I(1), I(2),...,
  I(M) that apply across all firms. Each firm belongs to exactly one class. The Brewer-Nash
  model has the following mandatory rules: - Brewer-Nash Read Rule: Subject S can
  read information object O from firm F(i) only if either (a) O is from the same firm
  as some object previously read by S *or* (b) O belongs to a class I(i) from which
  S has not previously read any object. (See: object, subject.) - Brewer-Nash Write
  Rule: Subject S can write information object O to firm F(i) only if (a) S can read
  O by the Brewer-Nash Read Rule *and* (b) no object can be read by S from a different
  firm F(j), no matter whether F(j) belongs to the same class as F(i) or to a different
  class.'
aliases: []
related_terms:
- bell-lapadula-model
- clark-wilson-model
- object
- subject
- security-model
- chinese-wall-policy
- proprietary-information
- conflict
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Normative / Defined term), a security model [BN89] to enforce the Chinese wall policy. (Compare: Bell-LaPadula model, Clark-Wilson model.) Tutorial: All proprietary information in the set of commercial firms F(1), F(2),..., F(N) is categorized into mutually exclusive conflict-of-interest classes I(1), I(2),..., I(M) that apply across all firms. Each firm belongs to exactly one class. The Brewer-Nash model has the following mandatory rules: - Brewer-Nash Read Rule: Subject S can read information object O from firm F(i) only if either (a) O is from the same firm as some object previously read by S *or* (b) O belongs to a class I(i) from which S has not previously read any object. (See: object, subject.) - Brewer-Nash Write Rule: Subject S can write information object O to firm F(i) only if (a) S can read O by the Brewer-Nash Read Rule *and* (b) no object can be read by S from a different firm F(j), no matter whether F(j) belongs to the same class as F(i) or to a different class.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "A security model [BN89] to enforce the Chinese wall policy. (Compare: Bell-LaPadula model, Clark-Wilson model.) Tutorial: All proprietary information in the set of commercial firms F(1), F(2),..., F(N) is categorized into mutually exclusive conflict-of-interest classes I(1), I(2),..., I(M) that apply across all firms. Each firm belongs to exactly one class. The Brewer-Nash model has the following mandatory rules: - Brewer-Nash Read Rule: Subject S can read information object O from firm F(i) only if either (a) O is from the same firm as some object previously read by S *or* (b) O belongs to a class I(i) from which S has not previously read any object. (See: object, subject.) - Brewer-Nash Write Rule: Subject S can write information object O to firm F(i) only if (a) S can read O by the Brewer-Nash Read Rule *and* (b) no object can be read by S from a different firm F(j), no matter whether F(j) belongs to the same class as F(i) or to a different class."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [bell-lapadula-model](bell-lapadula-model.md)
- [clark-wilson-model](clark-wilson-model.md)
- [object](object.md)
- [subject](subject.md)
- [security-model](security-model.md)
- [chinese-wall-policy](chinese-wall-policy.md)
- [proprietary-information](proprietary-information.md)
- [conflict](conflict.md)
