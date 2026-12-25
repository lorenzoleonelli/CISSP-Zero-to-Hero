---
term: Secure Sockets Layer (SSL)
slug: secure-sockets-layer-ssl
summary: 'A protocol used for protecting private information during transmission via
  the Internet. Note: SSL works by using the service public key to encrypt a secret
  key that is used to encrypt the data that is transferred over the SSL session.'
summary_source: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
aliases:
- SSL
- secure socket layer
- Secure Socket Layer
related_terms:
- public-key
- secret-key
review_status: sourced
sources:
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
---

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> A protocol used for protecting private information during transmission via the Internet. Note: SSL works by using the service public key to encrypt a secret key that is used to encrypt the data that is transferred over the SSL session. Most web browsers support SSL and many web sites use the protocol to obtain confidential user information, such as credit card numbers. By convention, URLs that require an SSL connection start with "https:" instead of "http:". The default port for SSL is 443.
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> An authentication and security protocol widely implemented in browsers and web servers. SSL has been superseded by the newer Transport Layer Security (TLS) protocol; TLS 1.0 is effectively SSL version 3.1.
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> Provides privacy and reliability between two communicating applications. It is designed to encapsulate other protocols, such as HTTP. SSL v3.0 was released in 1996. It has been succeeded by IETF's TLS.
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### IETF RFC 4949 — IETF RFC 4949
> (N) An Internet protocol (originally developed by Netscape Communications, Inc.) that uses connection-oriented end-to-end encryption to provide data confidentiality service and data integrity service for traffic between a client (often a web browser) and a server, and that can optionally provide peer entity authentication between the client and the server. (See: Transport Layer Security.)
>
> Tutorial: SSL has two layers; SSL's lower layer, the SSL Record Protocol, is layered on top of an IPS Transport-Layer protocol and encapsulates protocols that run in the upper layer. The upper- layer protocols are the three SSL management protocols -- SSL Handshake Protocol, SSL Change Cipher Spec Protocol, or SSL Alert Protocol -- and some Application-Layer protocol (e.g., HTTP).
>
> The SSL management protocols provide asymmetric cryptography for server authentication (verifying the server's identity to the client) and optional client authentication (verifying the client's identity to the server), and also enable them, before the application protocol transmits or receives data, to negotiate a symmetric encryption algorithm and secret session key (to use for data confidentiality service) and a keyed hash (to use for data integrity service).
>
> SSL is independent of the application it encapsulates, and any application can layer on top of SSL transparently. However, many Internet applications might be better served by IPsec.
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### SANS — SANS Glossary
> A protocol developed by Netscape for transmitting private documents via the Internet. SSL works by using a public key to encrypt data that's transferred over the SSL connection.
> Link: https://www.sans.org/security-resources/glossary-of-terms

## Related Terms
- [public-key](public-key.md)
- [secret-key](secret-key.md)
