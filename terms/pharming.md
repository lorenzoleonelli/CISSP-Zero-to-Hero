---
term: Pharming
slug: pharming
manual_locked: false
summary: Per SANS, this is a more sophisticated form of MITM attack. A user’s session
  is redirected to a masquerading website. This can be achieved by corrupting a DNS
  server on the Internet and pointing a URL to the masquerading website’s IP. Almost
  all users use a URL like www.worldbank.com instead of the real IP (192.86.99.140)
  of the website. Changing the pointers on a DNS server, the URL can be redirected
  to send traffic to the IP of the pseudo website. At the pseudo website, transactions
  can be mimicked and information like login credentials can be gathered. With this
  the attacker can access the real www.worldbank.com site and conduct transactions
  using the credentials of a valid user on that website. Per NIST CSRC (NIST SP 800-63-4),
  an attack in which an attacker causes the subscriber to be redirected to a fraudulent
  website, typically a fraudulent verifier/RP in the context of authentication. This
  could cause the subscriber to reveal sensitive information (e.g., a password) to
  the attacker, download harmful software, or contribute to a fraudulent act. This
  may be accomplished by corrupting an infrastructure service (e.g., the DNS) or the
  subscriber’s endpoint.
aliases: []
related_terms:
- attack
- session
- website
- server
- internet
- information
- login
- attacker
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: SANS
  ref: SANS Glossary
  url: https://www.sans.org/security-resources/glossary-of-terms
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4)
  url: https://csrc.nist.gov/glossary/term/pharming
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-44 Version 2)
  url: https://csrc.nist.gov/glossary/term/pharming
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/pharming
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/pharming
---

## Summary
Per SANS, this is a more sophisticated form of MITM attack. A user’s session is redirected to a masquerading website. This can be achieved by corrupting a DNS server on the Internet and pointing a URL to the masquerading website’s IP. Almost all users use a URL like www.worldbank.com instead of the real IP (192.86.99.140) of the website. Changing the pointers on a DNS server, the URL can be redirected to send traffic to the IP of the pseudo website. At the pseudo website, transactions can be mimicked and information like login credentials can be gathered. With this the attacker can access the real www.worldbank.com site and conduct transactions using the credentials of a valid user on that website. Per NIST CSRC (NIST SP 800-63-4), an attack in which an attacker causes the subscriber to be redirected to a fraudulent website, typically a fraudulent verifier/RP in the context of authentication. This could cause the subscriber to reveal sensitive information (e.g., a password) to the attacker, download harmful software, or contribute to a fraudulent act. This may be accomplished by corrupting an infrastructure service (e.g., the DNS) or the subscriber’s endpoint.

## Authoritative Sources
### SANS — SANS Glossary
> "This is a more sophisticated form of MITM attack. A user’s session is redirected to a masquerading website. This can be achieved by corrupting a DNS server on the Internet and pointing a URL to the masquerading website’s IP. Almost all users use a URL like www.worldbank.com instead of the real IP (192.86.99.140) of the website. Changing the pointers on a DNS server, the URL can be redirected to send traffic to the IP of the pseudo website. At the pseudo website, transactions can be mimicked and information like login credentials can be gathered. With this the attacker can access the real www.worldbank.com site and conduct transactions using the credentials of a valid user on that website."
> Link: https://www.sans.org/security-resources/glossary-of-terms

### NIST CSRC — NIST CSRC (NIST SP 800-63-4)
> "An attack in which an attacker causes the subscriber to be redirected to a fraudulent website, typically a fraudulent verifier/RP in the context of authentication. This could cause the subscriber to reveal sensitive information (e.g., a password) to the attacker, download harmful software, or contribute to a fraudulent act. This may be accomplished by corrupting an infrastructure service (e.g., the DNS) or the subscriber’s endpoint."
> Link: https://csrc.nist.gov/glossary/term/pharming

### NIST CSRC — NIST CSRC (NIST SP 800-44 Version 2)
> "Using technical means to redirect users into accessing a fake Web site masquerading as a legitimate one and divulging personal information."
> Link: https://csrc.nist.gov/glossary/term/pharming

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "An attack in which an attacker corrupts an infrastructure service such as DNS (Domain Name System) causing the subscriber to be misdirected to a forged verifier/RP, which could cause the subscriber to reveal sensitive information, download harmful software, or contribute to a fraudulent act."
> Link: https://csrc.nist.gov/glossary/term/pharming

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "An attack in which an Attacker corrupts an infrastructure service such as DNS (Domain Name Service) causing the Subscriber to be misdirected to a forged Verifier/RP, which could cause the Subscriber to reveal sensitive information, download harmful software or contribute to a fraudulent act."
> Link: https://csrc.nist.gov/glossary/term/pharming

## Related Terms
- [attack](attack.md)
- [session](session.md)
- [website](website.md)
- [server](server.md)
- [internet](internet.md)
- [information](information.md)
- [login](login.md)
- [attacker](attacker.md)
