---
term: nonce
slug: nonce
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-108r1), a time-varying value that has – at most
  – a negligible chance of repeating; for example, a random value that is generated
  anew for each use, a timestamp, a sequence number, or some combination of these.
  Per IETF RFC 4949 (Informational / Cross-reference), a random or non-repeating value
  that is included in data exchanged by a protocol, usually for the purpose of guaranteeing
  liveness and thus detecting and protecting against replay attacks. (See: fresh.).'
aliases: []
related_terms:
- fresh
- value
- negligible
- random-value
- timestamp
- sequence
- reference
- random
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-108r1)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56C Rev. 2)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST IR 8459)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-232)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-102)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-108, NIST SP 800-56C)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-135 Rev. 1)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-38A)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-38C, NIST SP 800-38D)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-44 Version 2)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56A Rev. 2)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-90A Rev. 1)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56B Rev. 2)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-133 Rev. 2)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-53 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8202)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8202)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-56B Rev. 1)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/nonce
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-108r1), a time-varying value that has – at most – a negligible chance of repeating; for example, a random value that is generated anew for each use, a timestamp, a sequence number, or some combination of these. Per IETF RFC 4949 (Informational / Cross-reference), a random or non-repeating value that is included in data exchanged by a protocol, usually for the purpose of guaranteeing liveness and thus detecting and protecting against replay attacks. (See: fresh.).

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-108r1)
> "A time-varying value that has – at most – a negligible chance of repeating; for example, a random value that is generated anew for each use, a timestamp, a sequence number, or some combination of these."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-56C Rev. 2)
> "A varying value that has, at most, a negligible chance of repeating; for example, a random value that is generated anew for each use, a timestamp, a sequence number, or some combination of these."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST IR 8459)
> "A value that is only used once."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-63-4)
> "A value used in security protocols that is never repeated with the same key. For example, nonces used as challenges in challenge-response authentication protocols must not be repeated until authentication keys are changed. Otherwise, there is a possibility of a replay attack. Using a nonce as a challenge is a different requirement than a random challenge because a nonce is not necessarily unpredictable."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-232)
> "An input value to the authenticated encryption algorithm that is used only once for encryption performed under a given key."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> "A random or non-repeating value that is included in data exchanged by a protocol, usually for the purpose of guaranteeing the transmittal of live data rather than replayed data, thus detecting and protecting against replay attacks."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-102)
> "A time-varying value that has at most a negligible chance of repeating, for example, a random value that is generated anew for each use, a timestamp, a sequence number, or some combination of these."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-108, NIST SP 800-56C)
> "A time-varying value that has at most a negligible chance of repeating – for example, a random value that is generated anew for each use, a timestamp, a sequence number, or some combination of these."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-135 Rev. 1)
> "A time-varying value that has at most a negligible chance of repeating; for example, a random value that is generated anew for each use, a time-stamp, a sequence number, or some combination of these. It can be a secret or non-secret value."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-38A)
> "A value that is used only once."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-38C, NIST SP 800-38D)
> "A value that is used only once within a specified context."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-44 Version 2)
> "A randomly generated value used to defeat “playback” attacks in communication protocols. One party randomly generates a nonce and sends it to the other party. The receiver encrypts it using the agreed upon secret key and returns it to the sender. Because the sender randomly generated the nonce, this defeats playback attacks because the replayer cannot know in advance the nonce the sender will generate. The receiver denies connections that do not have the correctly encrypted nonce."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-56A Rev. 2)
> "A time-varying value that has at most an acceptably small chance of repeating. For example, the nonce may be a random value that is generated anew for each use, a timestamp, a sequence number, or some combination of these."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "A value used in security protocols that is never repeated with the same key. For example, nonces used as challenges in challenge-response authentication protocols SHALL not be repeated until authentication keys are changed. Otherwise, there is a possibility of a replay attack. Using a nonce as a challenge is a different requirement than a random challenge, because a nonce is not necessarily unpredictable."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-90A Rev. 1)
> "A time-varying value that has at most a negligible chance of repeating, e.g., a random value that is generated anew for each use, a timestamp, a sequence number, or some combination of these."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-56B Rev. 2)
> "A time-varying value that has an acceptably small chance of repeating. For example, a nonce is a random value that is generated anew for each use, a timestamp, a sequence number, or some combination of these."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-133 Rev. 2)
> "A time-varying value that has (at most) an acceptably small chance of repeating. For example, the nonce may be a random value that is generated anew for each use, a timestamp, a sequence number, or some combination of these."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-53 Rev. 5)
> "A value used in security protocols that is never repeated with the same key. For example, nonces used as challenges in challenge-response authentication protocols are not repeated until the authentication keys are changed. Otherwise, there is a possibility of a replay attack."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NISTIR 8202)
> "See Nonce"
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NISTIR 8202)
> "See Cryptographic Nonce"
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-56B Rev. 1)
> "A time-varying value that has, at most, an acceptably small chance of repeating. For example, a nonce is a random value that is generated anew for each use, a timestamp, a sequence number, or some combination of these."
> Link: https://csrc.nist.gov/glossary/term/nonce

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "A value used in security protocols that is never repeated with the same key. For example, nonces used as challenges in challenge-response authentication protocols must not be repeated until authentication keys are changed. Otherwise, there is a possibility of a replay attack. Using a nonce as a challenge is a different requirement than a random challenge, because a nonce is not necessarily unpredictable."
> Link: https://csrc.nist.gov/glossary/term/nonce

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A random or non-repeating value that is included in data exchanged by a protocol, usually for the purpose of guaranteeing liveness and thus detecting and protecting against replay attacks. (See: fresh.)"
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [fresh](fresh.md)
- [value](value.md)
- [negligible](negligible.md)
- [random-value](random-value.md)
- [timestamp](timestamp.md)
- [sequence](sequence.md)
- [reference](reference.md)
- [random](random.md)
