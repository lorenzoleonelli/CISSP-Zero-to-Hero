---
term: SOCKS
slug: socks
manual_locked: false
summary: 'Per IETF RFC 4949 (Informational / Cross-reference), an Internet protocol
  [R1928] that provides a generalized proxy server that enables client-server applications
  (e.g., TELNET, FTP, or HTTP; running over either TCP or UDP) to use the services
  of a firewall. Tutorial: SOCKS is layered under the IPS Application Layer and above
  the Transport Layer. When a client inside a firewall wishes to establish a connection
  to an object that is reachable only through the firewall, it uses TCP to connect
  to the SOCKS server, negotiates with the server for the authentication method to
  be used, authenticates with the chosen method, and then sends a relay request. The
  SOCKS server evaluates the request, typically based on source and destination addresses,
  and either establishes the appropriate connection or denies it.'
aliases: []
related_terms:
- reference
- internet-protocol
- proxy-server
- client
- server
- telnet
- firewall
- application-layer
review_status: sourced_draft
review_reasons: []
sources:
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per IETF RFC 4949 (Informational / Cross-reference), an Internet protocol [R1928] that provides a generalized proxy server that enables client-server applications (e.g., TELNET, FTP, or HTTP; running over either TCP or UDP) to use the services of a firewall. Tutorial: SOCKS is layered under the IPS Application Layer and above the Transport Layer. When a client inside a firewall wishes to establish a connection to an object that is reachable only through the firewall, it uses TCP to connect to the SOCKS server, negotiates with the server for the authentication method to be used, authenticates with the chosen method, and then sends a relay request. The SOCKS server evaluates the request, typically based on source and destination addresses, and either establishes the appropriate connection or denies it.

## Authoritative Sources
### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "An Internet protocol [R1928] that provides a generalized proxy server that enables client-server applications (e.g., TELNET, FTP, or HTTP; running over either TCP or UDP) to use the services of a firewall. Tutorial: SOCKS is layered under the IPS Application Layer and above the Transport Layer. When a client inside a firewall wishes to establish a connection to an object that is reachable only through the firewall, it uses TCP to connect to the SOCKS server, negotiates with the server for the authentication method to be used, authenticates with the chosen method, and then sends a relay request. The SOCKS server evaluates the request, typically based on source and destination addresses, and either establishes the appropriate connection or denies it."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [reference](reference.md)
- [internet-protocol](internet-protocol.md)
- [proxy-server](proxy-server.md)
- [client](client.md)
- [server](server.md)
- [telnet](telnet.md)
- [firewall](firewall.md)
- [application-layer](application-layer.md)
