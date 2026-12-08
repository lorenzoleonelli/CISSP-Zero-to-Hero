---
term: Cookie
slug: cookie
manual_locked: false
summary: 'Per SANS, data exchanged between an HTTP server and a browser (a client
  of the server) to store state information on the client side and retrieve it later
  for server use. An HTTP server, when sending data to a client, may send along a
  cookie, which the client retains after the HTTP connection closes. A server can
  use this mechanism to maintain persistent client-side state information for HTTP-based
  applications, retrieving the state information in later connections. Per NIST CSRC
  (NIST IR 8459), a piece of state information supplied by a web server to a browser
  that is temporarily stored and returned to the server on any subsequent visits or
  requests. Per IETF RFC 4949, 1. (I) /HTTP/ Data exchanged between an HTTP server
  and a browser (a client of the server) to store state information on the client
  side and retrieve it later for server use. Tutorial: An HTTP server, when sending
  data to a client, may send along a cookie, which the client retains after the HTTP
  connection closes. A server can use this mechanism to maintain persistent client-side
  state information for HTTP-based applications, retrieving the state information
  in later connections. A cookie may include a description of the range of URLs for
  which the state is valid. Future requests made by the client in that range will
  also send the current value of the cookie to the server. Cookies can be used to
  generate profiles of web usage habits, and thus may infringe on personal privacy.
  2. (I) /IPsec/ Data objects exchanged by ISAKMP to prevent certain denial-of-service
  attacks during the establishment of a security association. 3. (D) /access control/
  Synonym for "capability token" or "ticket". Deprecated Definition: IDOCs SHOULD
  NOT use this term with definition 3; that would duplicate the meaning of better-
  established terms and mix concepts in a potentially misleading way.'
aliases: []
related_terms:
- server
- browser
- client
- state
- information
- mechanism
- client-side
- web-server
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST IR 8459)
  url: https://csrc.nist.gov/glossary/term/cookie
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, NIST SP 800-28 Version 2)
  url: https://csrc.nist.gov/glossary/term/cookie
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-69)
  url: https://csrc.nist.gov/glossary/term/cookie
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-114)
  url: https://csrc.nist.gov/glossary/term/cookie
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/cookie
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, data exchanged between an HTTP server and a browser (a client of the server) to store state information on the client side and retrieve it later for server use. An HTTP server, when sending data to a client, may send along a cookie, which the client retains after the HTTP connection closes. A server can use this mechanism to maintain persistent client-side state information for HTTP-based applications, retrieving the state information in later connections. Per NIST CSRC (NIST IR 8459), a piece of state information supplied by a web server to a browser that is temporarily stored and returned to the server on any subsequent visits or requests. Per IETF RFC 4949, 1. (I) /HTTP/ Data exchanged between an HTTP server and a browser (a client of the server) to store state information on the client side and retrieve it later for server use. Tutorial: An HTTP server, when sending data to a client, may send along a cookie, which the client retains after the HTTP connection closes. A server can use this mechanism to maintain persistent client-side state information for HTTP-based applications, retrieving the state information in later connections. A cookie may include a description of the range of URLs for which the state is valid. Future requests made by the client in that range will also send the current value of the cookie to the server. Cookies can be used to generate profiles of web usage habits, and thus may infringe on personal privacy. 2. (I) /IPsec/ Data objects exchanged by ISAKMP to prevent certain denial-of-service attacks during the establishment of a security association. 3. (D) /access control/ Synonym for "capability token" or "ticket". Deprecated Definition: IDOCs SHOULD NOT use this term with definition 3; that would duplicate the meaning of better- established terms and mix concepts in a potentially misleading way.

## Authoritative Sources
### SANS — SANS Glossary
> "Data exchanged between an HTTP server and a browser (a client of the server) to store state information on the client side and retrieve it later for server use. An HTTP server, when sending data to a client, may send along a cookie, which the client retains after the HTTP connection closes. A server can use this mechanism to maintain persistent client-side state information for HTTP-based applications, retrieving the state information in later connections."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST IR 8459)
> "A piece of state information supplied by a web server to a browser that is temporarily stored and returned to the server on any subsequent visits or requests."
> Link: https://csrc.nist.gov/glossary/term/cookie

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, NIST SP 800-28 Version 2)
> "A piece of state information supplied by a Web server to a browser, in a response for a requested resource, for the browser to store temporarily and return to the server on any subsequent visits or requests."
> Link: https://csrc.nist.gov/glossary/term/cookie

### NIST CSRC — NIST CSRC (NIST SP 800-69)
> "A small file that stores information for a Web site."
> Link: https://csrc.nist.gov/glossary/term/cookie

### NIST CSRC — NIST CSRC (NIST SP 800-114)
> "A small file that stores information for a Web site on a user’s computer."
> Link: https://csrc.nist.gov/glossary/term/cookie

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "A character string, placed in a web browser’s memory, which is available to websites within the same Internet domain as the server that placed them in the web browser. Cookies are used for many purposes and may be assertions or may contain pointers to assertions. See Section 9.1.1 for more information."
> Link: https://csrc.nist.gov/glossary/term/cookie

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) /HTTP/ Data exchanged between an HTTP server and a browser (a client of the server) to store state information on the client side and retrieve it later for server use. Tutorial: An HTTP server, when sending data to a client, may send along a cookie, which the client retains after the HTTP connection closes. A server can use this mechanism to maintain persistent client-side state information for HTTP-based applications, retrieving the state information in later connections. A cookie may include a description of the range of URLs for which the state is valid. Future requests made by the client in that range will also send the current value of the cookie to the server. Cookies can be used to generate profiles of web usage habits, and thus may infringe on personal privacy. 2. (I) /IPsec/ Data objects exchanged by ISAKMP to prevent certain denial-of-service attacks during the establishment of a security association. 3. (D) /access control/ Synonym for "capability token" or "ticket". Deprecated Definition: IDOCs SHOULD NOT use this term with definition 3; that would duplicate the meaning of better- established terms and mix concepts in a potentially misleading way."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [server](server.md)
- [browser](browser.md)
- [client](client.md)
- [state](state.md)
- [information](information.md)
- [mechanism](mechanism.md)
- [client-side](client-side.md)
- [web-server](web-server.md)
