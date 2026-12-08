---
term: Transaction
slug: transaction
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-63-4), a discrete digital event between a user
  and a system that supports a business or programmatic purpose. Per IETF RFC 4949,
  1. (I) A unit of interaction between an external entity and a system, or between
  components within a system, that involves a series of system actions or events.
  2. (O) "A discrete event between user and systems that supports a business or programmatic
  purpose." [M0404] Tutorial: To maintain secure state, transactions need to be processed
  coherently and reliably. Usually, they need to be designed to be atomic, consistent,
  isolated, and durable [Gray]: - "Atomic": All actions and events that comprise the
  transaction are guaranteed to be completed successfully, or else the result is as
  if none at all were executed. - "Consistent": The transaction satisfies correctness
  constraints defined for the data that is being processed. - "Isolated": If two transactions
  are performed concurrently, they do not interfere with each other, and it appears
  as though the system performs one at a time. - "Durable": System state and transaction
  semantics survive system failures.'
aliases: []
related_terms:
- event
- backup
- entity
- secure-state
- correctness
- constraints
- state
- semantics
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4)
  url: https://csrc.nist.gov/glossary/term/transaction
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/transaction
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 1800-17b, NIST SP 1800-17c, NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/transaction
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8202)
  url: https://csrc.nist.gov/glossary/term/transaction
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 8301)
  url: https://csrc.nist.gov/glossary/term/transaction
- name: IETF RFC 4949
  ref: IETF RFC 4949
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-63-4), a discrete digital event between a user and a system that supports a business or programmatic purpose. Per IETF RFC 4949, 1. (I) A unit of interaction between an external entity and a system, or between components within a system, that involves a series of system actions or events. 2. (O) "A discrete event between user and systems that supports a business or programmatic purpose." [M0404] Tutorial: To maintain secure state, transactions need to be processed coherently and reliably. Usually, they need to be designed to be atomic, consistent, isolated, and durable [Gray]: - "Atomic": All actions and events that comprise the transaction are guaranteed to be completed successfully, or else the result is as if none at all were executed. - "Consistent": The transaction satisfies correctness constraints defined for the data that is being processed. - "Isolated": If two transactions are performed concurrently, they do not interfere with each other, and it appears as though the system performs one at a time. - "Durable": System state and transaction semantics survive system failures.

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-63-4)
> "A discrete digital event between a user and a system that supports a business or programmatic purpose."
> Link: https://csrc.nist.gov/glossary/term/transaction

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "A discrete event between a user and a system that supports a business or programmatic purpose.
A government digital system may have multiple categories or types of transactions, which may require separate analysis within the overall digital identity risk assessment."
> Link: https://csrc.nist.gov/glossary/term/transaction

### NIST CSRC — NIST CSRC (NIST SP 1800-17b, NIST SP 1800-17c, NIST SP 800-63-3)
> "A discrete event between a user and a system that supports a business or programmatic purpose. A government digital system may have multiple categories or types of transactions, which may require separate analysis within the overall digital identity risk assessment."
> Link: https://csrc.nist.gov/glossary/term/transaction

### NIST CSRC — NIST CSRC (NISTIR 8202)
> "A recording of an event, such as the transfer of assets (digital currency, units of inventory, etc.) between parties, or the creation of new assets."
> Link: https://csrc.nist.gov/glossary/term/transaction

### NIST CSRC — NIST CSRC (NISTIR 8301)
> "A recording of an event, such as the transfer of tokens between parties, or the creation of new assets."
> Link: https://csrc.nist.gov/glossary/term/transaction

### IETF RFC 4949 — IETF RFC 4949
> "1. (I) A unit of interaction between an external entity and a system, or between components within a system, that involves a series of system actions or events. 2. (O) "A discrete event between user and systems that supports a business or programmatic purpose." [M0404] Tutorial: To maintain secure state, transactions need to be processed coherently and reliably. Usually, they need to be designed to be atomic, consistent, isolated, and durable [Gray]: - "Atomic": All actions and events that comprise the transaction are guaranteed to be completed successfully, or else the result is as if none at all were executed. - "Consistent": The transaction satisfies correctness constraints defined for the data that is being processed. - "Isolated": If two transactions are performed concurrently, they do not interfere with each other, and it appears as though the system performs one at a time. - "Durable": System state and transaction semantics survive system failures."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [event](event.md)
- [backup](backup.md)
- [entity](entity.md)
- [secure-state](secure-state.md)
- [correctness](correctness.md)
- [constraints](constraints.md)
- [state](state.md)
- [semantics](semantics.md)
