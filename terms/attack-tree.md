---
term: attack tree
slug: attack-tree
manual_locked: false
summary: 'Per NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022), a branching, hierarchical
  data structure that represents a set of potential approaches to achieving an event
  in which system security is penetrated or compromised in a specified way. Per IETF
  RFC 4949 (Informational / Cross-reference), a branching, hierarchical data structure
  that represents a set of potential approaches to achieving an event in which system
  security is penetrated or compromised in a specified way. [Moor] Tutorial: Attack
  trees are special cases of fault trees. The security incident that is the goal of
  the attack is represented as the root node of the tree, and the ways that an attacker
  could reach that goal are iteratively and incrementally represented as branches
  and subnodes of the tree. Each subnode defines a subgoal, and each subgoal may have
  its own set of further subgoals, etc. The final nodes on the paths outward from
  the root, i.e., the leaf nodes, represent different ways to initiate an attack.
  Each node other than a leaf is either an AND-node or an OR-node. To achieve the
  goal represented by an AND-node, the subgoals represented by all of that node''s
  subnodes must be achieved; and for an OR-node, at least one of the subgoals must
  be achieved. Branches can be labeled with values representing difficulty, cost,
  or other attack attributes, so that alternative attacks can be compared.'
aliases: []
related_terms:
- event
- backup
- negative-control-security
- metadata-compromised
- reference
- attack
- security-incident
- attacker
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
  url: https://csrc.nist.gov/glossary/term/attack_tree
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022), a branching, hierarchical data structure that represents a set of potential approaches to achieving an event in which system security is penetrated or compromised in a specified way. Per IETF RFC 4949 (Informational / Cross-reference), a branching, hierarchical data structure that represents a set of potential approaches to achieving an event in which system security is penetrated or compromised in a specified way. [Moor] Tutorial: Attack trees are special cases of fault trees. The security incident that is the goal of the attack is represented as the root node of the tree, and the ways that an attacker could reach that goal are iteratively and incrementally represented as branches and subnodes of the tree. Each subnode defines a subgoal, and each subgoal may have its own set of further subgoals, etc. The final nodes on the paths outward from the root, i.e., the leaf nodes, represent different ways to initiate an attack. Each node other than a leaf is either an AND-node or an OR-node. To achieve the goal represented by an AND-node, the subgoals represented by all of that node's subnodes must be achieved; and for an OR-node, at least one of the subgoals must be achieved. Branches can be labeled with values representing difficulty, cost, or other attack attributes, so that alternative attacks can be compared.

## Authoritative Sources
### NIST CSRC — NIST CSRC (CNSSI 4009-2015, CNSSI 4009-2022)
> "A branching, hierarchical data structure that represents a set of potential approaches to achieving an event in which system security is penetrated or compromised in a specified way."
> Link: https://csrc.nist.gov/glossary/term/attack_tree

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "A branching, hierarchical data structure that represents a set of potential approaches to achieving an event in which system security is penetrated or compromised in a specified way. [Moor] Tutorial: Attack trees are special cases of fault trees. The security incident that is the goal of the attack is represented as the root node of the tree, and the ways that an attacker could reach that goal are iteratively and incrementally represented as branches and subnodes of the tree. Each subnode defines a subgoal, and each subgoal may have its own set of further subgoals, etc. The final nodes on the paths outward from the root, i.e., the leaf nodes, represent different ways to initiate an attack. Each node other than a leaf is either an AND-node or an OR-node. To achieve the goal represented by an AND-node, the subgoals represented by all of that node's subnodes must be achieved; and for an OR-node, at least one of the subgoals must be achieved. Branches can be labeled with values representing difficulty, cost, or other attack attributes, so that alternative attacks can be compared."
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [event](event.md)
- [backup](backup.md)
- [negative-control-security](negative-control-security.md)
- [metadata-compromised](metadata-compromised.md)
- [reference](reference.md)
- [attack](attack.md)
- [security-incident](security-incident.md)
- [attacker](attacker.md)
