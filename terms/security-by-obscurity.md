---
term: security by obscurity
slug: security-by-obscurity
summary: Security by Obscurity is a controversial security practice that relies on
  keeping the inner workings, flaws, or implementation details of a system hidden
  as the primary means of protection.
summary_source: Huntress Cybersecurity 101
aliases: []
related_terms: []
review_status: sourced
sources:
- name: Huntress
  ref: Huntress Cybersecurity 101
  url: https://www.huntress.com/cybersecurity-education/cybersecurity-101
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

### Huntress — Huntress Cybersecurity 101
> Security by Obscurity is a controversial security practice that relies on keeping the inner workings, flaws, or implementation details of a system hidden as the primary means of protection.
> Link: https://www.huntress.com/cybersecurity-education/cybersecurity-101

### IETF RFC 4949 — IETF RFC 4949
> (O) Attempting to maintain or increase security of a system by keeping secret the design or construction of a security mechanism.
>
> Tutorial: This approach has long been discredited in cryptography, where the phrase refers to trying to keep an algorithm secret, rather than just concealing the keys [Schn]. One must assume that mass-produced or widely fielded cryptographic devices eventually will be lost or stolen and, therefore, that the algorithms will be reverse engineered and become known to the adversary. Thus, one should rely on only those algorithms and protocols that are strong enough to have been published widely, and have been peer reviewed for long enough that their flaws have been found and removed. For example, NIST used a long, public process to select AES to replace DES.
>
> In computer and network security, the principle of "no security by obscurity" also applies to security mechanisms other than cryptography. For example, if the design and implementation of a protocol for access control are strong, then reading the protocol's source code should not enable you to find a way to evade the protection and penetrate the system.
> Link: https://datatracker.ietf.org/doc/html/rfc4949
