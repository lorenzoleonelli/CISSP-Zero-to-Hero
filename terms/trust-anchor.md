---
term: trust anchor
slug: trust-anchor
manual_locked: false
summary: 'Per NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4), a public or symmetric
  key that is trusted because it is built directly into hardware or software or securely
  provisioned via out-of-band means rather than because it is vouched for by another
  trusted entity (e.g., in a public-key certificate). A trust anchor may have name
  or policy constraints that limit its scope. Per IETF RFC 4949 (Informational / Cross-reference),
  /PKI/ An established point of trust (usually based on the authority of some person,
  office, or organization) from which a certificate user begins the validation of
  a certification path. (See: apex trust anchor, path validation, trust anchor CA,
  trust anchor certificate, trust anchor key.) Usage: IDOCs that use this term SHOULD
  state a definition for it because it is used in various ways in existing IDOCs and
  other PKI literature. The literature almost always uses this term in a sense that
  is equivalent to this definition, but usage often differs with regard to what constitutes
  the point of trust. Tutorial: A trust anchor may be defined as being based on a
  public key, a CA, a public-key certificate, or some combination or variation of
  those: - 1. A public key as a point of trust: Although a certification path is defined
  as beginning with a "sequence of public-key certificates", an implementation of
  a path validation process might not explicitly handle a root certificate as part
  of the path, but instead begin the process by using a trusted root key to verify
  the signature on a certificate that was issued by the root. Therefore, "trust anchor"
  is sometimes defined as just a public key. (See: root key, trust anchor key, trusted
  key.) - 2. A CA as a point of trust: A trusted public key is just one of the data
  elements needed for path validation; the IPS path validation algorithm [R3280] also
  needs the name of the CA to which that key belongs, i.e., the DN of the issuer of
  the first X.509 certificate to be validated on the path. (See: issue.) Therefore,
  "trust anchor" is sometimes defined as either just a CA (where some public key is
  implied) or as a CA together with a specified public key belonging to that CA. (See:
  root, trust anchor CA, trusted CA.) Example: "A public key and the name of a [CA]
  that is used to validate the first certificate in a sequence of certificates. The
  trust anchor public key is used to verify the signature on a certificate issued
  by a trust anchor [CA]." [SP57] - 3. A public-key certificate as a point of trust:
  Besides the trusted CA''s public key and name, the path validation algorithm needs
  to know the digital signature algorithm and any associated parameters with which
  the public key is used, and also any constraints that have been placed on the set
  of paths that may be validated using the key. All of this information is available
  from a CA''s public-key certificate. Therefore, "trust anchor" is sometimes defined
  as a public-key certificate of a CA. (See: root certificate, trust anchor certificate,
  trusted certificate.) - 4. Combinations: Combinations and variations of the first
  three definitions are also used in the PKI literature. Example: "trust anchor information".
  The IPS standard for path validation [R3280] specifies the information that describes
  "a CA that serves as a trust anchor for the certification path. The trust anchor
  information includes: (a) the trusted issuer name, (b) the trusted public key algorithm,
  (c) the trusted public key, and (d) optionally, the trusted public key parameters
  associated with the public key. The trust anchor information may be provided to
  the path processing procedure in the form of a self-signed certificate. The trusted
  anchor information is trusted because it was delivered to the path processing procedure
  by some trustworthy out-of-band procedure. If the trusted public key algorithm requires
  parameters, then the parameters are provided along with the trusted public key.".'
aliases: []
related_terms:
- apex-trust-anchor
- path-validation
- trust-anchor-ca
- trust-anchor-certificate
- trust-anchor-key
- root-key
- trusted-key
- issue
- root
- trusted-ca
- root-certificate
- trusted-certificate
- public
review_status: needs_review
review_reasons:
- multiple_source_definitions
sources:
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-152)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-3)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-81-2)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (CNSSI 4009-2015)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NISTIR 7682)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: NIST CSRC
  ref: NIST CSRC (NIST SP 800-63-2)
  url: https://csrc.nist.gov/glossary/term/trust_anchor
- name: IETF RFC 4949
  ref: IETF RFC 4949 (Informational / Cross-reference)
  url: https://datatracker.ietf.org/doc/html/rfc4949
---

## Summary
Per NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4), a public or symmetric key that is trusted because it is built directly into hardware or software or securely provisioned via out-of-band means rather than because it is vouched for by another trusted entity (e.g., in a public-key certificate). A trust anchor may have name or policy constraints that limit its scope. Per IETF RFC 4949 (Informational / Cross-reference), /PKI/ An established point of trust (usually based on the authority of some person, office, or organization) from which a certificate user begins the validation of a certification path. (See: apex trust anchor, path validation, trust anchor CA, trust anchor certificate, trust anchor key.) Usage: IDOCs that use this term SHOULD state a definition for it because it is used in various ways in existing IDOCs and other PKI literature. The literature almost always uses this term in a sense that is equivalent to this definition, but usage often differs with regard to what constitutes the point of trust. Tutorial: A trust anchor may be defined as being based on a public key, a CA, a public-key certificate, or some combination or variation of those: - 1. A public key as a point of trust: Although a certification path is defined as beginning with a "sequence of public-key certificates", an implementation of a path validation process might not explicitly handle a root certificate as part of the path, but instead begin the process by using a trusted root key to verify the signature on a certificate that was issued by the root. Therefore, "trust anchor" is sometimes defined as just a public key. (See: root key, trust anchor key, trusted key.) - 2. A CA as a point of trust: A trusted public key is just one of the data elements needed for path validation; the IPS path validation algorithm [R3280] also needs the name of the CA to which that key belongs, i.e., the DN of the issuer of the first X.509 certificate to be validated on the path. (See: issue.) Therefore, "trust anchor" is sometimes defined as either just a CA (where some public key is implied) or as a CA together with a specified public key belonging to that CA. (See: root, trust anchor CA, trusted CA.) Example: "A public key and the name of a [CA] that is used to validate the first certificate in a sequence of certificates. The trust anchor public key is used to verify the signature on a certificate issued by a trust anchor [CA]." [SP57] - 3. A public-key certificate as a point of trust: Besides the trusted CA's public key and name, the path validation algorithm needs to know the digital signature algorithm and any associated parameters with which the public key is used, and also any constraints that have been placed on the set of paths that may be validated using the key. All of this information is available from a CA's public-key certificate. Therefore, "trust anchor" is sometimes defined as a public-key certificate of a CA. (See: root certificate, trust anchor certificate, trusted certificate.) - 4. Combinations: Combinations and variations of the first three definitions are also used in the PKI literature. Example: "trust anchor information". The IPS standard for path validation [R3280] specifies the information that describes "a CA that serves as a trust anchor for the certification path. The trust anchor information includes: (a) the trusted issuer name, (b) the trusted public key algorithm, (c) the trusted public key, and (d) optionally, the trusted public key parameters associated with the public key. The trust anchor information may be provided to the path processing procedure in the form of a self-signed certificate. The trusted anchor information is trusted because it was delivered to the path processing procedure by some trustworthy out-of-band procedure. If the trusted public key algorithm requires parameters, then the parameters are provided along with the trusted public key.".

## Authoritative Sources
### NIST CSRC — NIST CSRC (NIST SP 800-63-4, NIST SP 800-63A-4)
> "A public or symmetric key that is trusted because it is built directly into hardware or software or securely provisioned via out-of-band means rather than because it is vouched for by another trusted entity (e.g., in a public-key certificate). A trust anchor may have name or policy constraints that limit its scope."
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-152)
> "A CA with one or more trusted certificates containing public keys that exist at the base of a tree of trust or as the strongest link in a chain of trust and upon which a Public Key Infrastructure is constructed. “Trust anchor” also refers to the certificate of this CA."
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
> "1. An authoritative entity for which trust is assumed. In a PKI, a trust anchor is a certification authority, which is represented by a certificate that is used to verify the signature on a certificate issued by that trust-anchor. The security of the validation process depends upon the authenticity and integrity of the trust anchor's certificate. Trust anchor certificates are often distributed as self-signed certificates."
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 4)
> "2. The self-signed public key certificate of a trusted CA."
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-63-3)
> "A public or symmetric key that is trusted because it is directly built into hardware or software, or securely provisioned via out-of-band means, rather than because it is vouched for by another trusted entity (e.g. in a public key certificate). A trust anchor may have name or policy constraints limiting its scope."
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-81-2)
> "A configured DNSKEY RR or DS RR hash of a DNSKEY RR. A validating DNSSEC-aware resolver uses this public key or hash as a starting point for building the authentication chain to a signed DNS response. In general, a validating resolver will need to obtain the initial values of its trust anchors via some secure or trusted means outside the DNS protocol. The presence of a trust anchor also implies that the resolver should expect the zone to which the trust anchor points to be signed. This is sometimes referred to as a “secure entry point.”"
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 2 Rev.1)
> "An authoritative entity represented by a public key and associated data (see RFC 5914)."
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (CNSSI 4009-2015)
> "An established point of trust (usually based on the authority of some person, office, or organization) from which an entity begins the validation of an authorized process or authorized (signed) package. A "trust anchor" is sometimes defined as just a public key used for different purposes (e.g., validating a certification authority (CA), validating a signed software package or key, validating the process (or person) loading the signed software or key)."
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 5)
> "1. An authoritative entity for which trust is assumed. In a PKI, a trust anchor is a certification authority, which is represented by a certificate that is used to verify the signature on a certificate issued by that trust-anchor. The security of the validation process depends upon the authenticity and integrity of the trust anchor’s certificate. Trust anchor certificates are often distributed as self-signed certificates. 2. The self-signed public key certificate of a trusted CA."
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NISTIR 7682)
> "The key for a certificate authority who issues certificates or authorizes others to do so on its behalf"
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-57 Part 1 Rev. 3)
> "A public key and the name of a certification authority that is used to validate the first certificate in a sequence of certificates. The trust anchor’s public key is used to verify the signature on a certificate issued by a trust-anchor certification authority. The security of the validation process depends upon the authenticity and integrity of the trust anchor. Trust anchors are often distributed as self-signed certificates."
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### NIST CSRC — NIST CSRC (NIST SP 800-63-2)
> "A public or symmetric key that is trusted because it is directly built into hardware or software, or securely provisioned via out-of-band means, rather than because it is vouched for by another trusted entity (e.g. in a public key certificate)."
> Link: https://csrc.nist.gov/glossary/term/trust_anchor

### IETF RFC 4949 — IETF RFC 4949 (Informational / Cross-reference)
> "/PKI/ An established point of trust (usually based on the authority of some person, office, or organization) from which a certificate user begins the validation of a certification path. (See: apex trust anchor, path validation, trust anchor CA, trust anchor certificate, trust anchor key.) Usage: IDOCs that use this term SHOULD state a definition for it because it is used in various ways in existing IDOCs and other PKI literature. The literature almost always uses this term in a sense that is equivalent to this definition, but usage often differs with regard to what constitutes the point of trust. Tutorial: A trust anchor may be defined as being based on a public key, a CA, a public-key certificate, or some combination or variation of those: - 1. A public key as a point of trust: Although a certification path is defined as beginning with a "sequence of public-key certificates", an implementation of a path validation process might not explicitly handle a root certificate as part of the path, but instead begin the process by using a trusted root key to verify the signature on a certificate that was issued by the root. Therefore, "trust anchor" is sometimes defined as just a public key. (See: root key, trust anchor key, trusted key.) - 2. A CA as a point of trust: A trusted public key is just one of the data elements needed for path validation; the IPS path validation algorithm [R3280] also needs the name of the CA to which that key belongs, i.e., the DN of the issuer of the first X.509 certificate to be validated on the path. (See: issue.) Therefore, "trust anchor" is sometimes defined as either just a CA (where some public key is implied) or as a CA together with a specified public key belonging to that CA. (See: root, trust anchor CA, trusted CA.) Example: "A public key and the name of a [CA] that is used to validate the first certificate in a sequence of certificates. The trust anchor public key is used to verify the signature on a certificate issued by a trust anchor [CA]." [SP57] - 3. A public-key certificate as a point of trust: Besides the trusted CA's public key and name, the path validation algorithm needs to know the digital signature algorithm and any associated parameters with which the public key is used, and also any constraints that have been placed on the set of paths that may be validated using the key. All of this information is available from a CA's public-key certificate. Therefore, "trust anchor" is sometimes defined as a public-key certificate of a CA. (See: root certificate, trust anchor certificate, trusted certificate.) - 4. Combinations: Combinations and variations of the first three definitions are also used in the PKI literature. Example: "trust anchor information". The IPS standard for path validation [R3280] specifies the information that describes "a CA that serves as a trust anchor for the certification path. The trust anchor information includes: (a) the trusted issuer name, (b) the trusted public key algorithm, (c) the trusted public key, and (d) optionally, the trusted public key parameters associated with the public key. The trust anchor information may be provided to the path processing procedure in the form of a self-signed certificate. The trusted anchor information is trusted because it was delivered to the path processing procedure by some trustworthy out-of-band procedure. If the trusted public key algorithm requires parameters, then the parameters are provided along with the trusted public key.""
> Link: https://datatracker.ietf.org/doc/html/rfc4949

## Related Terms
- [apex-trust-anchor](apex-trust-anchor.md)
- [path-validation](path-validation.md)
- [trust-anchor-ca](trust-anchor-ca.md)
- [trust-anchor-certificate](trust-anchor-certificate.md)
- [trust-anchor-key](trust-anchor-key.md)
- [root-key](root-key.md)
- [trusted-key](trusted-key.md)
- [issue](issue.md)
- [root](root.md)
- [trusted-ca](trusted-ca.md)
- [root-certificate](root-certificate.md)
- [trusted-certificate](trusted-certificate.md)
- [public](public.md)
