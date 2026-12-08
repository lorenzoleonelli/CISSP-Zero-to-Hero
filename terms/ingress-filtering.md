---
term: Ingress Filtering
slug: ingress-filtering
manual_locked: false
summary: 'Per SANS, ingress Filtering is filtering inbound traffic. Per NIST CSRC
  (NIST SP 800-41 Rev. 1), filtering of incoming network traffic. Per IETF RFC 4949
  (Informational / Cross-reference), a method [R2827] for countering attacks that
  use packets with false IP source addresses, by blocking such packets at the boundary
  between connected networks. Tutorial: Suppose network A of an internet service provider
  (ISP) includes a filtering router that is connected to customer network B, and an
  attacker in B at IP source address "foo" attempts to send packets with false source
  address "bar" into A. The false address may be either fixed or randomly changing,
  and it may either be unreachable or be a forged address that legitimately exists
  within either B or some other network C. In ingress filtering, the ISP''s router
  blocks all inbound packet that arrive from B with a source address that is not within
  the range of legitimately advertised addresses for B. This method does not prevent
  all attacks that can originate from B, but the actual source of such attacks can
  be more easily traced because the originating network is known.'
aliases: []
related_terms:
- network-traffic
- reference
- boundary
- network
- internet
- service-provider
- filtering-router
- customer
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-41 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/ingress_filtering
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, ingress Filtering is filtering inbound traffic. Per NIST CSRC (NIST SP 800-41 Rev. 1), filtering of incoming network traffic. Per IETF RFC 4949 (Informational / Cross-reference), a method [R2827] for countering attacks that use packets with false IP source addresses, by blocking such packets at the boundary between connected networks. Tutorial: Suppose network A of an internet service provider (ISP) includes a filtering router that is connected to customer network B, and an attacker in B at IP source address "foo" attempts to send packets with false source address "bar" into A. The false address may be either fixed or randomly changing, and it may either be unreachable or be a forged address that legitimately exists within either B or some other network C. In ingress filtering, the ISP's router blocks all inbound packet that arrive from B with a source address that is not within the range of legitimately advertised addresses for B. This method does not prevent all attacks that can originate from B, but the actual source of such attacks can be more easily traced because the originating network is known.

## Authoritative Sources
### SANS — SANS Glossary
> "Ingress Filtering is filtering inbound traffic."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-41 Rev. 1)
> "Filtering of incoming network traffic."
> Link: https://csrc.nist.gov/glossary/term/ingress_filtering

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A method [R2827] for countering attacks that use packets with false IP source addresses, by blocking such packets at the boundary between connected networks. Tutorial: Suppose network A of an internet service provider (ISP) includes a filtering router that is connected to customer network B, and an attacker in B at IP source address "foo" attempts to send packets with false source address "bar" into A. The false address may be either fixed or randomly changing, and it may either be unreachable or be a forged address that legitimately exists within either B or some other network C. In ingress filtering, the ISP's router blocks all inbound packet that arrive from B with a source address that is not within the range of legitimately advertised addresses for B. This method does not prevent all attacks that can originate from B, but the actual source of such attacks can be more easily traced because the originating network is known."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [network-traffic](network-traffic.md)
- [reference](reference.md)
- [boundary](boundary.md)
- [network](network.md)
- [internet](internet.md)
- [service-provider](service-provider.md)
- [filtering-router](filtering-router.md)
- [customer](customer.md)
