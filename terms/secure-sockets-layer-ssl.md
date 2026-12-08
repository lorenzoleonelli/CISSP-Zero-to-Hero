---
term: Secure Sockets Layer (SSL)
slug: secure-sockets-layer-ssl
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-63-4), an authentication and security protocol
  that is widely implemented in browsers and web servers. TLS provides confidentiality,
  certificate-based authentication of the receiving (server) endpoint, and certificate-based
  authentication of the originating (client) endpoint. TLS is specified in [RFC8446]
  and [SP800-52]. Per IETF RFC 4949 (Normative / Defined term), an Internet protocol
  (originally developed by Netscape Communications, Inc.) that uses connection-oriented
  end-to-end encryption to provide data confidentiality service and data integrity
  service for traffic between a client (often a web browser) and a server, and that
  can optionally provide peer entity authentication between the client and the server.
  (See: Transport Layer Security.) Tutorial: SSL has two layers; SSL''s lower layer,
  the SSL Record Protocol, is layered on top of an IPS Transport-Layer protocol and
  encapsulates protocols that run in the upper layer. The upper- layer protocols are
  the three SSL management protocols -- SSL Handshake Protocol, SSL Change Cipher
  Spec Protocol, or SSL Alert Protocol -- and some Application-Layer protocol (e.g.,
  HTTP). The SSL management protocols provide asymmetric cryptography for server authentication
  (verifying the server''s identity to the client) and optional client authentication
  (verifying the client''s identity to the server), and also enable them, before the
  application protocol transmits or receives data, to negotiate a symmetric encryption
  algorithm and secret session key (to use for data confidentiality service) and a
  keyed hash (to use for data integrity service). SSL is independent of the application
  it encapsulates, and any application can layer on top of SSL transparently. However,
  many Internet applications might be better served by IPsec.'
aliases:
- Secure Sockets Layer
- SSL
related_terms:
- tls
- authentication
- negative-control-security
- protocol
- confidentiality
- certificate
- server
- endpoint
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-21B)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-21B)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-21B)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-95)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/secure_sockets_layer
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Normative / Defined term)
  url: https://datatracker.ietf.org/doc/html/rfc4949
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-63-4), an authentication and security protocol that is widely implemented in browsers and web servers. TLS provides confidentiality, certificate-based authentication of the receiving (server) endpoint, and certificate-based authentication of the originating (client) endpoint. TLS is specified in [RFC8446] and [SP800-52]. Per IETF RFC 4949 (Normative / Defined term), an Internet protocol (originally developed by Netscape Communications, Inc.) that uses connection-oriented end-to-end encryption to provide data confidentiality service and data integrity service for traffic between a client (often a web browser) and a server, and that can optionally provide peer entity authentication between the client and the server. (See: Transport Layer Security.) Tutorial: SSL has two layers; SSL's lower layer, the SSL Record Protocol, is layered on top of an IPS Transport-Layer protocol and encapsulates protocols that run in the upper layer. The upper- layer protocols are the three SSL management protocols -- SSL Handshake Protocol, SSL Change Cipher Spec Protocol, or SSL Alert Protocol -- and some Application-Layer protocol (e.g., HTTP). The SSL management protocols provide asymmetric cryptography for server authentication (verifying the server's identity to the client) and optional client authentication (verifying the client's identity to the server), and also enable them, before the application protocol transmits or receives data, to negotiate a symmetric encryption algorithm and secret session key (to use for data confidentiality service) and a keyed hash (to use for data integrity service). SSL is independent of the application it encapsulates, and any application can layer on top of SSL transparently. However, many Internet applications might be better served by IPsec.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-63-4)
> "An authentication and security protocol that is widely implemented in browsers and web servers. TLS provides confidentiality, certificate-based authentication of the receiving (server) endpoint, and certificate-based authentication of the originating (client) endpoint. TLS is specified in [RFC8446] and [SP800-52]."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> "Provides privacy and data integrity between two communicating applications. It is designed to encapsulate other protocols, such as HTTP. TLS v1.0 was released in 1999, providing slight modifications to SSL 3.0."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 1800-21B)
> "A security protocol providing privacy and data integrity between two communicating applications. The protocol is composed of two layers: the TLS Record Protocol and the TLS Handshake Protocol."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> "Provides privacy and reliability between two communicating applications. It is designed to encapsulate other protocols, such as HTTP. SSL v3.0 was released in 1996. It has been succeeded by IETF's TLS."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> "A protocol used for protecting private information during transmission via the Internet. Note: SSL works by using the service public key to encrypt a secret key that is used to encrypt the data that is transferred over the SSL session. Most web browsers support SSL and many web sites use the protocol to obtain confidential user information, such as credit card numbers. By convention, URLs that require an SSL connection start with "https:" instead of "http:". The default port for SSL is 443."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "See Transport Layer Security (TLS)."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by RFC 5246. TLS is similar to the older SSL protocol, and TLS 1.0 is effectively SSL version 3.1. NIST SP 800-52, Guidelines for the Selection and Use of Transport Layer Security (TLS) Implementations, specifies how TLS is to be used in government applications."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by RFC 5246. TLS is similar to the older SSL protocol, and TLS 1.0 is effectively SSL version 3.1. NIST SP 800-52, Guidelines for the Selection and Use of Transport Layer Security (TLS) Implementations [NIST SP 800-52], specifies how TLS is to be used in government applications."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by RFC 5246 and RFC 8446."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "An authentication and security protocol widely implemented in browsers and web servers. SSL has been superseded by the newer Transport Layer Security (TLS) protocol; TLS 1.0 is effectively SSL version 3.1."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by [RFC 2246], [RFC 3546], and [RFC 5246]. TLS is similar to the older Secure Sockets Layer (SSL) protocol, and TLS 1.0 is effectively SSL version 3.1. NIST SP 800-52, Guidelines for the Selection and Use of Transport Layer Security (TLS) Implementations specifies how TLS is to be used in government applications."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "An Internet protocol (originally developed by Netscape Communications, Inc.) that uses connection-oriented end-to-end encryption to provide data confidentiality service and data integrity service for traffic between a client (often a web browser) and a server, and that can optionally provide peer entity authentication between the client and the server. (See: Transport Layer Security.) Tutorial: SSL has two layers; SSL's lower layer, the SSL Record Protocol, is layered on top of an IPS Transport-Layer protocol and encapsulates protocols that run in the upper layer. The upper- layer protocols are the three SSL management protocols -- SSL Handshake Protocol, SSL Change Cipher Spec Protocol, or SSL Alert Protocol -- and some Application-Layer protocol (e.g., HTTP). The SSL management protocols provide asymmetric cryptography for server authentication (verifying the server's identity to the client) and optional client authentication (verifying the client's identity to the server), and also enable them, before the application protocol transmits or receives data, to negotiate a symmetric encryption algorithm and secret session key (to use for data confidentiality service) and a keyed hash (to use for data integrity service). SSL is independent of the application it encapsulates, and any application can layer on top of SSL transparently. However, many Internet applications might be better served by IPsec."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### NIST CSRC — NIST CSRC (NIST SP 800-63-4)
> "An authentication and security protocol that is widely implemented in browsers and web servers. TLS provides confidentiality, certificate-based authentication of the receiving (server) endpoint, and certificate-based authentication of the originating (client) endpoint. TLS is specified in [RFC8446] and [SP800-52]."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> "Provides privacy and data integrity between two communicating applications. It is designed to encapsulate other protocols, such as HTTP. TLS v1.0 was released in 1999, providing slight modifications to SSL 3.0."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 1800-21B)
> "A security protocol providing privacy and data integrity between two communicating applications. The protocol is composed of two layers: the TLS Record Protocol and the TLS Handshake Protocol."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> "Provides privacy and reliability between two communicating applications. It is designed to encapsulate other protocols, such as HTTP. SSL v3.0 was released in 1996. It has been succeeded by IETF's TLS."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> "A protocol used for protecting private information during transmission via the Internet. Note: SSL works by using the service public key to encrypt a secret key that is used to encrypt the data that is transferred over the SSL session. Most web browsers support SSL and many web sites use the protocol to obtain confidential user information, such as credit card numbers. By convention, URLs that require an SSL connection start with "https:" instead of "http:". The default port for SSL is 443."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "See Transport Layer Security (TLS)."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by RFC 5246. TLS is similar to the older SSL protocol, and TLS 1.0 is effectively SSL version 3.1. NIST SP 800-52, Guidelines for the Selection and Use of Transport Layer Security (TLS) Implementations, specifies how TLS is to be used in government applications."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by RFC 5246. TLS is similar to the older SSL protocol, and TLS 1.0 is effectively SSL version 3.1. NIST SP 800-52, Guidelines for the Selection and Use of Transport Layer Security (TLS) Implementations [NIST SP 800-52], specifies how TLS is to be used in government applications."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by RFC 5246 and RFC 8446."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "An authentication and security protocol widely implemented in browsers and web servers. SSL has been superseded by the newer Transport Layer Security (TLS) protocol; TLS 1.0 is effectively SSL version 3.1."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by [RFC 2246], [RFC 3546], and [RFC 5246]. TLS is similar to the older Secure Sockets Layer (SSL) protocol, and TLS 1.0 is effectively SSL version 3.1. NIST SP 800-52, Guidelines for the Selection and Use of Transport Layer Security (TLS) Implementations specifies how TLS is to be used in government applications."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "An Internet protocol (originally developed by Netscape Communications, Inc.) that uses connection-oriented end-to-end encryption to provide data confidentiality service and data integrity service for traffic between a client (often a web browser) and a server, and that can optionally provide peer entity authentication between the client and the server. (See: Transport Layer Security.) Tutorial: SSL has two layers; SSL's lower layer, the SSL Record Protocol, is layered on top of an IPS Transport-Layer protocol and encapsulates protocols that run in the upper layer. The upper- layer protocols are the three SSL management protocols -- SSL Handshake Protocol, SSL Change Cipher Spec Protocol, or SSL Alert Protocol -- and some Application-Layer protocol (e.g., HTTP). The SSL management protocols provide asymmetric cryptography for server authentication (verifying the server's identity to the client) and optional client authentication (verifying the client's identity to the server), and also enable them, before the application protocol transmits or receives data, to negotiate a symmetric encryption algorithm and secret session key (to use for data confidentiality service) and a keyed hash (to use for data integrity service). SSL is independent of the application it encapsulates, and any application can layer on top of SSL transparently. However, many Internet applications might be better served by IPsec."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### NIST CSRC — NIST CSRC (NIST SP 800-63-4)
> "An authentication and security protocol that is widely implemented in browsers and web servers. TLS provides confidentiality, certificate-based authentication of the receiving (server) endpoint, and certificate-based authentication of the originating (client) endpoint. TLS is specified in [RFC8446] and [SP800-52]."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> "Provides privacy and data integrity between two communicating applications. It is designed to encapsulate other protocols, such as HTTP. TLS v1.0 was released in 1999, providing slight modifications to SSL 3.0."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 1800-21B)
> "A security protocol providing privacy and data integrity between two communicating applications. The protocol is composed of two layers: the TLS Record Protocol and the TLS Handshake Protocol."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-95)
> "Provides privacy and reliability between two communicating applications. It is designed to encapsulate other protocols, such as HTTP. SSL v3.0 was released in 1996. It has been succeeded by IETF's TLS."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> "A protocol used for protecting private information during transmission via the Internet. Note: SSL works by using the service public key to encrypt a secret key that is used to encrypt the data that is transferred over the SSL session. Most web browsers support SSL and many web sites use the protocol to obtain confidential user information, such as credit card numbers. By convention, URLs that require an SSL connection start with "https:" instead of "http:". The default port for SSL is 443."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "See Transport Layer Security (TLS)."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by RFC 5246. TLS is similar to the older SSL protocol, and TLS 1.0 is effectively SSL version 3.1. NIST SP 800-52, Guidelines for the Selection and Use of Transport Layer Security (TLS) Implementations, specifies how TLS is to be used in government applications."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by RFC 5246. TLS is similar to the older SSL protocol, and TLS 1.0 is effectively SSL version 3.1. NIST SP 800-52, Guidelines for the Selection and Use of Transport Layer Security (TLS) Implementations [NIST SP 800-52], specifies how TLS is to be used in government applications."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 1800-16B, NIST SP 1800-16C, NIST SP 1800-16D)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by RFC 5246 and RFC 8446."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "An authentication and security protocol widely implemented in browsers and web servers. SSL has been superseded by the newer Transport Layer Security (TLS) protocol; TLS 1.0 is effectively SSL version 3.1."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "An authentication and security protocol widely implemented in browsers and web servers. TLS is defined by [RFC 2246], [RFC 3546], and [RFC 5246]. TLS is similar to the older Secure Sockets Layer (SSL) protocol, and TLS 1.0 is effectively SSL version 3.1. NIST SP 800-52, Guidelines for the Selection and Use of Transport Layer Security (TLS) Implementations specifies how TLS is to be used in government applications."
> Link: https://csrc.nist.gov/glossary/term/secure_sockets_layer

### IETF RFC 4949 — IETF RFC 4949 (Normative / Defined term)
> "An Internet protocol (originally developed by Netscape Communications, Inc.) that uses connection-oriented end-to-end encryption to provide data confidentiality service and data integrity service for traffic between a client (often a web browser) and a server, and that can optionally provide peer entity authentication between the client and the server. (See: Transport Layer Security.) Tutorial: SSL has two layers; SSL's lower layer, the SSL Record Protocol, is layered on top of an IPS Transport-Layer protocol and encapsulates protocols that run in the upper layer. The upper- layer protocols are the three SSL management protocols -- SSL Handshake Protocol, SSL Change Cipher Spec Protocol, or SSL Alert Protocol -- and some Application-Layer protocol (e.g., HTTP). The SSL management protocols provide asymmetric cryptography for server authentication (verifying the server's identity to the client) and optional client authentication (verifying the client's identity to the server), and also enable them, before the application protocol transmits or receives data, to negotiate a symmetric encryption algorithm and secret session key (to use for data confidentiality service) and a keyed hash (to use for data integrity service). SSL is independent of the application it encapsulates, and any application can layer on top of SSL transparently. However, many Internet applications might be better served by IPsec."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "See: Secure Sockets Layer."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [tls](tls.md)
- [authentication](authentication.md)
- [negative-control-security](negative-control-security.md)
- [protocol](protocol.md)
- [confidentiality](confidentiality.md)
- [certificate](certificate.md)
- [server](server.md)
- [endpoint](endpoint.md)
