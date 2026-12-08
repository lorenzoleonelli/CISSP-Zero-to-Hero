---
term: CANEWARE
slug: caneware
manual_locked: false
summary: 'Per IETF RFC 4949 (Other / Non-security term), an end-to-end encryption
  system for computer data networks that was developed by the U.S. DoD in the 1980s
  to provide host- to-host data confidentiality service for datagrams in OSIRM Layer
  3. [Roge] (Compare: BLACKER, IPsec.) Tutorial: Each user host connects to its own
  bump-in-the-wire encryption device called a CANEWARE Front End (CFE), through which
  the host connects to the subnetwork. CANEWARE uses symmetric encryption for CFE-to-CFE
  traffic, but also uses FIREFLY to establish those session keys. The public-key certificates
  issued by the FIREFLY system include credentials for mandatory access control. For
  discretionary access control, the system also includes one or more centralized CANEWARE
  Control Processors (CCPs) that connect to the subnetwork, maintain a database for
  discretionary access control authorizations, and communicate those authorizations
  to assigned sets of CFEs. The CANEWARE system is MLS in only two of the three ways
  that BLACKER is MLS: (a) Like BLACKER BFEs, CFEs form a security perimeter around
  a subnetwork, separating user hosts from the subnetwork, so that the subnetwork
  can operate at a different security level than the hosts. (b) Like BLACKER, the
  CANEWARE components are trusted to separate datagrams of different security levels,
  so that each datagram of a given security level can be received only by a host that
  is authorized for that security level; and thus CANEWARE can separate host communities
  that operate at different security levels. (c) Unlike a BFE, the host side of a
  CFE is not MLS, and treats all packets received from a user host as being at the
  same mandatory security level.'
aliases: []
related_terms:
- blacker
- internet-protocol-security-ipsec
- negative-control-security
- end-to-end-encryption
- backup
- computer
- data-confidentiality-service
- open-systems-interconnection-osi-reference-model-osirm
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Other / Non-security term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Other / Non-security term), an end-to-end encryption system for computer data networks that was developed by the U.S. DoD in the 1980s to provide host- to-host data confidentiality service for datagrams in OSIRM Layer 3. [Roge] (Compare: BLACKER, IPsec.) Tutorial: Each user host connects to its own bump-in-the-wire encryption device called a CANEWARE Front End (CFE), through which the host connects to the subnetwork. CANEWARE uses symmetric encryption for CFE-to-CFE traffic, but also uses FIREFLY to establish those session keys. The public-key certificates issued by the FIREFLY system include credentials for mandatory access control. For discretionary access control, the system also includes one or more centralized CANEWARE Control Processors (CCPs) that connect to the subnetwork, maintain a database for discretionary access control authorizations, and communicate those authorizations to assigned sets of CFEs. The CANEWARE system is MLS in only two of the three ways that BLACKER is MLS: (a) Like BLACKER BFEs, CFEs form a security perimeter around a subnetwork, separating user hosts from the subnetwork, so that the subnetwork can operate at a different security level than the hosts. (b) Like BLACKER, the CANEWARE components are trusted to separate datagrams of different security levels, so that each datagram of a given security level can be received only by a host that is authorized for that security level; and thus CANEWARE can separate host communities that operate at different security levels. (c) Unlike a BFE, the host side of a CFE is not MLS, and treats all packets received from a user host as being at the same mandatory security level.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Other / Non-security term)
> "An end-to-end encryption system for computer data networks that was developed by the U.S. DoD in the 1980s to provide host- to-host data confidentiality service for datagrams in OSIRM Layer 3. [Roge] (Compare: BLACKER, IPsec.) Tutorial: Each user host connects to its own bump-in-the-wire encryption device called a CANEWARE Front End (CFE), through which the host connects to the subnetwork. CANEWARE uses symmetric encryption for CFE-to-CFE traffic, but also uses FIREFLY to establish those session keys. The public-key certificates issued by the FIREFLY system include credentials for mandatory access control. For discretionary access control, the system also includes one or more centralized CANEWARE Control Processors (CCPs) that connect to the subnetwork, maintain a database for discretionary access control authorizations, and communicate those authorizations to assigned sets of CFEs. The CANEWARE system is MLS in only two of the three ways that BLACKER is MLS: (a) Like BLACKER BFEs, CFEs form a security perimeter around a subnetwork, separating user hosts from the subnetwork, so that the subnetwork can operate at a different security level than the hosts. (b) Like BLACKER, the CANEWARE components are trusted to separate datagrams of different security levels, so that each datagram of a given security level can be received only by a host that is authorized for that security level; and thus CANEWARE can separate host communities that operate at different security levels. (c) Unlike a BFE, the host side of a CFE is not MLS, and treats all packets received from a user host as being at the same mandatory security level."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [blacker](blacker.md)
- [internet-protocol-security-ipsec](internet-protocol-security-ipsec.md)
- [negative-control-security](negative-control-security.md)
- [end-to-end-encryption](end-to-end-encryption.md)
- [backup](backup.md)
- [computer](computer.md)
- [data-confidentiality-service](data-confidentiality-service.md)
- [open-systems-interconnection-osi-reference-model-osirm](open-systems-interconnection-osi-reference-model-osirm.md)
