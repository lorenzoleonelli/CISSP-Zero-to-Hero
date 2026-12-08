---
term: SOCKS
slug: socks
manual_locked: false
summary: 'Per SANS, a protocol that a proxy server can use to accept requests from
  client users in a company''s network so that it can forward them across the Internet.
  SOCKS uses sockets to represent and keep track of individual connections. The client
  side of SOCKS is built into certain Web browsers and the server side can be added
  to a proxy server. Per IETF RFC 4949 (Informational / Cross-reference), an Internet
  protocol [R1928] that provides a generalized proxy server that enables client-server
  applications (e.g., TELNET, FTP, or HTTP; running over either TCP or UDP) to use
  the services of a firewall. Tutorial: SOCKS is layered under the IPS Application
  Layer and above the Transport Layer. When a client inside a firewall wishes to establish
  a connection to an object that is reachable only through the firewall, it uses TCP
  to connect to the SOCKS server, negotiates with the server for the authentication
  method to be used, authenticates with the chosen method, and then sends a relay
  request. The SOCKS server evaluates the request, typically based on source and destination
  addresses, and either establishes the appropriate connection or denies it.'
aliases: []
related_terms:
- protocol
- proxy-server
- client
- network
- internet
- individual
- server
- reference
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
Per SANS, a protocol that a proxy server can use to accept requests from client users in a company's network so that it can forward them across the Internet. SOCKS uses sockets to represent and keep track of individual connections. The client side of SOCKS is built into certain Web browsers and the server side can be added to a proxy server. Per IETF RFC 4949 (Informational / Cross-reference), an Internet protocol [R1928] that provides a generalized proxy server that enables client-server applications (e.g., TELNET, FTP, or HTTP; running over either TCP or UDP) to use the services of a firewall. Tutorial: SOCKS is layered under the IPS Application Layer and above the Transport Layer. When a client inside a firewall wishes to establish a connection to an object that is reachable only through the firewall, it uses TCP to connect to the SOCKS server, negotiates with the server for the authentication method to be used, authenticates with the chosen method, and then sends a relay request. The SOCKS server evaluates the request, typically based on source and destination addresses, and either establishes the appropriate connection or denies it.

## Authoritative Sources
### SANS — SANS Glossary
> "A protocol that a proxy server can use to accept requests from client users in a company's network so that it can forward them across the Internet. SOCKS uses sockets to represent and keep track of individual connections. The client side of SOCKS is built into certain Web browsers and the server side can be added to a proxy server."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "An Internet protocol [R1928] that provides a generalized proxy server that enables client-server applications (e.g., TELNET, FTP, or HTTP; running over either TCP or UDP) to use the services of a firewall. Tutorial: SOCKS is layered under the IPS Application Layer and above the Transport Layer. When a client inside a firewall wishes to establish a connection to an object that is reachable only through the firewall, it uses TCP to connect to the SOCKS server, negotiates with the server for the authentication method to be used, authenticates with the chosen method, and then sends a relay request. The SOCKS server evaluates the request, typically based on source and destination addresses, and either establishes the appropriate connection or denies it."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [protocol](protocol.md)
- [proxy-server](proxy-server.md)
- [client](client.md)
- [network](network.md)
- [internet](internet.md)
- [individual](individual.md)
- [server](server.md)
- [reference](reference.md)
