---
term: Session
slug: session
manual_locked: false
summary: 'Per SANS, a session is a virtual connection between two hosts by which network
  traffic is passed. Per NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4), a persistent
  interaction between a subscriber and an endpoint, either an RP or a CSP. A session
  begins with an authentication event and ends with a session termination event. A
  session is bound by the use of a session secret that the subscriber’s software (e.g.,
  browser, application, OS) can present to the RP to prove association of the session
  with the authentication event. Per IETF RFC 4949, 1a. (I) /computer usage/ A continuous
  period of time, usually initiated by a login, during which a user accesses a computer
  system. 1b. (I) /computer activity/ The set of transactions or other computer activities
  that are performed by or for a user during a period of computer usage. 2. (I) /access
  control/ A temporary mapping of a principal to one or more roles. (See: role-based
  access control.) Tutorial: A user establishes a session as a principal and activates
  some subset of roles to which the principal has been assigned. The authorizations
  available to the principal in the session are the union of the permissions of all
  the roles activated in the session. Each session is associated with a single principal
  and, therefore, with a single user. A principal may have multiple, concurrent sessions
  and may activate a different set of roles in each session. 3. (I) /computer network/
  A persistent but (normally) temporary association between a user agent (typically
  a client) and a second process (typically a server). The association may persist
  across multiple exchanges of data, including multiple connections. (Compare: security
  association.).'
aliases: []
related_terms:
- rbac
- specialty-area-sa
- network-traffic
- subscriber
- endpoint
- authentication-event
- event
- metadata-bound
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
  url: https://csrc.nist.gov/glossary/term/session
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/session
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-17b, NIST SP 1800-17c)
  url: https://csrc.nist.gov/glossary/term/session
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per SANS, a session is a virtual connection between two hosts by which network traffic is passed. Per NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4), a persistent interaction between a subscriber and an endpoint, either an RP or a CSP. A session begins with an authentication event and ends with a session termination event. A session is bound by the use of a session secret that the subscriber’s software (e.g., browser, application, OS) can present to the RP to prove association of the session with the authentication event. Per IETF RFC 4949, 1a. (I) /computer usage/ A continuous period of time, usually initiated by a login, during which a user accesses a computer system. 1b. (I) /computer activity/ The set of transactions or other computer activities that are performed by or for a user during a period of computer usage. 2. (I) /access control/ A temporary mapping of a principal to one or more roles. (See: role-based access control.) Tutorial: A user establishes a session as a principal and activates some subset of roles to which the principal has been assigned. The authorizations available to the principal in the session are the union of the permissions of all the roles activated in the session. Each session is associated with a single principal and, therefore, with a single user. A principal may have multiple, concurrent sessions and may activate a different set of roles in each session. 3. (I) /computer network/ A persistent but (normally) temporary association between a user agent (typically a client) and a second process (typically a server). The association may persist across multiple exchanges of data, including multiple connections. (Compare: security association.).

## Authoritative Sources
### SANS — SANS Glossary
> "A session is a virtual connection between two hosts by which network traffic is passed."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
> "A persistent interaction between a subscriber and an endpoint, either an RP or a CSP. A session begins with an authentication event and ends with a session termination event. A session is bound by the use of a session secret that the subscriber’s software (e.g., browser, application, OS) can present to the RP to prove association of the session with the authentication event."
> Link: https://csrc.nist.gov/glossary/term/session

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "A persistent interaction between a subscriber and an endpoint, either an RP or a CSP. A session begins with an authentication event and ends with a session termination event. A session is bound by use of a session secret that the subscriber’s software (a browser, application, or OS) can present to the RP or CSP in lieu of the subscriber’s authentication credentials."
> Link: https://csrc.nist.gov/glossary/term/session

### NIST CSRC — NIST CSRC (NIST SP 1800-17b, NIST SP 1800-17c)
> "A persistent interaction between a subscriber and an end point, either a relying party or a Credential Service Provider. A session begins with an authentication event and ends with a session termination event. A session is bound by use of a session secret that the subscriber’s software (a browser, application, or operating system) can present to the relying party or the Credential Service Provider in lieu of the subscriber’s authentication credentials."
> Link: https://csrc.nist.gov/glossary/term/session

### IETF RFC 4949 — IETF RFC 4949
> "1a. (I) /computer usage/ A continuous period of time, usually initiated by a login, during which a user accesses a computer system. 1b. (I) /computer activity/ The set of transactions or other computer activities that are performed by or for a user during a period of computer usage. 2. (I) /access control/ A temporary mapping of a principal to one or more roles. (See: role-based access control.) Tutorial: A user establishes a session as a principal and activates some subset of roles to which the principal has been assigned. The authorizations available to the principal in the session are the union of the permissions of all the roles activated in the session. Each session is associated with a single principal and, therefore, with a single user. A principal may have multiple, concurrent sessions and may activate a different set of roles in each session. 3. (I) /computer network/ A persistent but (normally) temporary association between a user agent (typically a client) and a second process (typically a server). The association may persist across multiple exchanges of data, including multiple connections. (Compare: security association.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [rbac](rbac.md)
- [specialty-area-sa](specialty-area-sa.md)
- [network-traffic](network-traffic.md)
- [subscriber](subscriber.md)
- [endpoint](endpoint.md)
- [authentication-event](authentication-event.md)
- [event](event.md)
- [metadata-bound](metadata-bound.md)
