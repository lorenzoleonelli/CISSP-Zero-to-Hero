---
term: SOCKS
slug: socks
summary: 'An Internet protocol [R1928] that provides a generalized proxy server that
  enables client-server applications (e.g., TELNET, FTP, or HTTP; running over either
  TCP or UDP) to use the services of a firewall. Tutorial: SOCKS is layered under
  the IPS Application Layer and above the Transport Layer.'
summary_source: IETF RFC 4949
aliases: []
related_terms:
- internet-protocol-ip
- proxy-server
- file-transfer-protocol-ftp
- hypertext-transfer-protocol-http
- transmission-control-protocol-tcp
- user-datagram-protocol-udp
- ips-intrusion-prevention-system
- application-layer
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
> (I) An Internet protocol [R1928] that provides a generalized proxy server that enables client-server applications (e.g., TELNET, FTP, or HTTP; running over either TCP or UDP) to use the services of a firewall.
>
> Tutorial: SOCKS is layered under the IPS Application Layer and above the Transport Layer. When a client inside a firewall wishes to establish a connection to an object that is reachable only through the firewall, it uses TCP to connect to the SOCKS server, negotiates with the server for the authentication method to be used, authenticates with the chosen method, and then sends a relay request. The SOCKS server evaluates the request, typically based on source and destination addresses, and either establishes the appropriate connection or denies it.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### SANS — SANS Glossary
> A protocol that a proxy server can use to accept requests from client users in a company's network so that it can forward them across the Internet. SOCKS uses sockets to represent and keep track of individual connections. The client side of SOCKS is built into certain Web browsers and the server side can be added to a proxy server.
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [internet-protocol-ip](internet-protocol-ip.md)
- [proxy-server](proxy-server.md)
- [file-transfer-protocol-ftp](file-transfer-protocol-ftp.md)
- [hypertext-transfer-protocol-http](hypertext-transfer-protocol-http.md)
- [transmission-control-protocol-tcp](transmission-control-protocol-tcp.md)
- [user-datagram-protocol-udp](user-datagram-protocol-udp.md)
- [ips-intrusion-prevention-system](ips-intrusion-prevention-system.md)
- [application-layer](application-layer.md)
