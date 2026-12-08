---
term: Tiny Fragment Attack
slug: tiny-fragment-attack
manual_locked: false
summary: 'Per SANS, with many IP implementations it is possible to impose an unusually
  small fragment size on outgoing packets. If the fragment size is made small enough
  to force some of a TCP packet''s TCP header fields into the second fragment, filter
  rules that specify patterns for those fields will not match. If the filtering implementation
  does not enforce a minimum fragment size, a disallowed packet might be passed because
  it didn''t hit a match in the filter. STD 5, RFC 791 states: Every Internet module
  must be able to forward a datagram of 68 octets without further fragmentation. This
  is because an Internet header may be up to 60 octets, and the minimum fragment is
  8 octets.'
aliases: []
related_terms:
- packet
- header
- filter
- match
- implementation
- disallowed
- internet
- module
review_status: sourced_draft
review_reasons: []
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

## Summary
Per SANS, with many IP implementations it is possible to impose an unusually small fragment size on outgoing packets. If the fragment size is made small enough to force some of a TCP packet's TCP header fields into the second fragment, filter rules that specify patterns for those fields will not match. If the filtering implementation does not enforce a minimum fragment size, a disallowed packet might be passed because it didn't hit a match in the filter. STD 5, RFC 791 states: Every Internet module must be able to forward a datagram of 68 octets without further fragmentation. This is because an Internet header may be up to 60 octets, and the minimum fragment is 8 octets.

## Authoritative Sources
### SANS — SANS Glossary
> "With many IP implementations it is possible to impose an unusually small fragment size on outgoing packets. If the fragment size is made small enough to force some of a TCP packet's TCP header fields into the second fragment, filter rules that specify patterns for those fields will not match. If the filtering implementation does not enforce a minimum fragment size, a disallowed packet might be passed because it didn't hit a match in the filter. STD 5, RFC 791 states: Every Internet module must be able to forward a datagram of 68 octets without further fragmentation. This is because an Internet header may be up to 60 octets, and the minimum fragment is 8 octets."
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [packet](packet.md)
- [header](header.md)
- [filter](filter.md)
- [match](match.md)
- [implementation](implementation.md)
- [disallowed](disallowed.md)
- [internet](internet.md)
- [module](module.md)
