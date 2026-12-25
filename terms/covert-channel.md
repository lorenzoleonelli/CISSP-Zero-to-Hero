---
term: Covert Channel
slug: covert-channel
summary: An unintended or unauthorized intra-system channel that enables two cooperating
  entities to transfer information in a way that violates the system's security policy
  but does not exceed the entities' access authorizations.
summary_source: IETF RFC 4949
aliases:
- Covert Channels
related_terms:
- security-policy
review_status: sourced
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

### IETF RFC 4949 — IETF RFC 4949
> 1. (I) An unintended or unauthorized intra-system channel that enables two cooperating entities to transfer information in a way that violates the system's security policy but does not exceed the entities' access authorizations. (See: covert storage channel, covert timing channel, out-of-band, tunnel.)
>
> 2. (O) "A communications channel that allows two cooperating processes to transfer information in a manner that violates the system's security policy." [NCS04]
>
> Tutorial: The cooperating entities can be either two insiders or an insider and an outsider. Of course, an outsider has no access authorization at all. A covert channel is a system feature that the system architects neither designed nor intended for information transfer.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### SANS — SANS Glossary
> Covert Channels are the means by which information can be communicated between two parties in a covert fashion using normal system operations. For example by changing the amount of hard drive space that is available on a file server can be used to communicate information.
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [security-policy](security-policy.md)
