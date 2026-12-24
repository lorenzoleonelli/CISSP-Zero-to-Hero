---
term: IP Security Protocol (IPsec)
slug: ip-security-protocol-ipsec
manual_locked: false
summary: '1a. (I) The name of the IETF working group that is specifying an architecture
  [R2401, R4301] and set of protocols to provide security services for IP traffic.
  (See: AH, ESP, IKE, SAD, SPD. Compare: IPSO.) 1b.'
summary_source: IETF RFC 4949
aliases:
- IP Security Protocol
- IPsec
related_terms:
- authentication-header-ah
- encapsulating-security-payload-esp
- internet-key-exchange-ike
- security-association-database-sad
- security-policy-database-spd
- internet-protocol-security-option-ipso
- transport-mode
- tunnel-mode
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### IETF RFC 4949 — IETF RFC 4949
> 1a. (I) The name of the IETF working group that is specifying an architecture [R2401, R4301] and set of protocols to provide security services for IP traffic. (See: AH, ESP, IKE, SAD, SPD. Compare: IPSO.)
>
> 1b. (I) A collective name for the IP security architecture [R4301] and associated set of protocols (primarily AH, ESP, and IKE).
>
> Usage: In IDOCs that use the abbreviation "IPsec", the letters "IP" SHOULD be in uppercase, and the letters "sec" SHOULD NOT.
>
> Tutorial: The security services provided by IPsec include access control service, connectionless data integrity service, data origin authentication service, protection against replays (detection of the arrival of duplicate datagrams, within a constrained window), data confidentiality service, and limited traffic-flow confidentiality. IPsec specifies (a) security protocols (AH and ESP), (b) security associations (what they are, how they work, how they are managed, and associated processing),
>
> (c) key management (IKE), and (d) algorithms for authentication and encryption. Implementation of IPsec is optional for IP version 4, but mandatory for IP version 6. (See: transport mode, tunnel mode.)
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [authentication-header-ah](authentication-header-ah.md)
- [encapsulating-security-payload-esp](encapsulating-security-payload-esp.md)
- [internet-key-exchange-ike](internet-key-exchange-ike.md)
- [security-association-database-sad](security-association-database-sad.md)
- [security-policy-database-spd](security-policy-database-spd.md)
- [internet-protocol-security-option-ipso](internet-protocol-security-option-ipso.md)
- [transport-mode](transport-mode.md)
- [tunnel-mode](tunnel-mode.md)
