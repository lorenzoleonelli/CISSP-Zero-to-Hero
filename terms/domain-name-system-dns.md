---
term: Domain Name System (DNS)
slug: domain-name-system-dns
summary: The system by which Internet domain names and addresses are tracked and regulated
  as defined by IETF RFC 1034 and other related RFCs.
summary_source: NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16D)
aliases:
- DNS
related_terms:
- domain-name
- internet-engineering-task-force-ietf
review_status: sourced
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16D)
  url: https://csrc.nist.gov/glossary/term/dns
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

### NIST CSRC — NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16D)
> The system by which Internet domain names and addresses are tracked and regulated as defined by IETF RFC 1034 and other related RFCs.
> Link: https://csrc.nist.gov/glossary/term/dns

### IETF RFC 4949 — IETF RFC 4949
> (I) The main Internet operations database, which is distributed over a collection of servers and used by client software for purposes such as (a) translating a domain name-style host name into an IP address (e.g., "rosslyn.bbn.com" translates to "192.1.7.10") and (b) locating a host that accepts mail for a given mailbox address. (RFC 1034) (See: domain name.)
>
> Tutorial: The DNS has three major components:
> - Domain name space and resource records: Specifications for the tree-structured domain name space, and data associated with the names.
> - Name servers: Programs that hold information about a subset of the tree's structure and data holdings, and also hold pointers to other name servers that can provide information from any part of the tree.
> - Resolvers: Programs that extract information from name servers in response to client requests; typically, system routines directly accessible to user programs.
>
> Extensions to the DNS [R4033, R4034, R4035] support (a) key distribution for public keys needed for the DNS and for other protocols, (b) data origin authentication service and data
>
> integrity service for resource records, (c) data origin authentication service for transactions between resolvers and servers, and (d) access control of records.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### SANS — SANS Glossary
> The domain name system (DNS) is the way that Internet domain names are located and translated into Internet Protocol addresses. A domain name is a meaningful and easy-to-remember "handle" for an Internet address.
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [domain-name](domain-name.md)
- [internet-engineering-task-force-ietf](internet-engineering-task-force-ietf.md)
