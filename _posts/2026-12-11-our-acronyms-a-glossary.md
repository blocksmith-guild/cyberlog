---
layout: post
title: "ZMT, KIS, ZeNiX and the Rest: A Glossary of Our Acronyms"
date: 2026-12-11 00:05:00 +0100
description: "Security writing is dense with acronyms, and ours more than most. Here is the reference list: the industry terms we use, the names we coined, and the ones we have retired."
tags: [glossary, zero-material, reference]
---

Security writing is full of acronyms, and ours more than most. Over the years we have coined names for the ideas behind BlockSmith, renamed some of them as the ideas got sharper, and kept using the industry's standard vocabulary alongside them.

This post is the reference list. Bookmark it, and come back when an article throws a ZMT or a KIS at you without warning.

## Our own vocabulary

These are the terms we coined. You will not find them in a standards document, so this is where they are defined.

### Zero-Material

The core idea: a system should not hold the secret material that an attacker would want to steal.

| Acronym | Meaning |
|---|---|
| ZMA | The Zero Material Advantage |
| ZMT | Zero Material Token |
| ZMP | Zero-Material Projections; also Zero-Material Proofs |
| ZMTP | Zero-Material Token Projection |
| ZMRP | Zero-Material Recoverable Projection |
| ZMS | Zero Material Signature |
| ZMSI | Zero Material Signature Inviolability |
| ZMCI | Zero Material Consensus Inviolability |
| ZML | Zero Material Ledger |
| ZMR | Zero Material Registry |
| ZM-RI | Zero Material Registry Integration |
| ZMPAM | Zero Material Privilege Access Management |
| ZSD | Zero-Material Segregation of Duties |
| ZM-Suite | Zero Material Suite |
| BZMC | BlockSmith Zero Material Commitment |
| ZePTO | Zero Projection Token |
| ZAS | Zero Ambient Shield |
| ZL-Suite | Zero Liability Suite |

### Zero-Knowledge and vaultless tokenization

| Acronym | Meaning |
|---|---|
| ZTP / ZKTP | Zero-Knowledge Token Protocol |
| ZKTA | Zero-Knowledge Zero-Material Architecture |
| ZKTE | Zero-Knowledge Zero-Material Engine |
| ZKAT | Zero-Knowledge Ambiguous Tokenization |
| ZKAI | Zero Knowledge Authorization Inviolability |
| ZKII | Zero Knowledge Intent Inviolability |
| VLT | Vaultless Token |
| VT | Vaulted Token |
| VL-ZKT | Vaultless Zero Knowledge Tokenization |
| VL-ZTTS | Vaultless Zero Trust Token Service |
| V-ZTTS | Vaulted Zero Trust Token Service |
| SilT | Silent Token Protocol |
| SSP | Staggered Shard Protocol |
| TFS | Time-Fractured Secrets |
| MPM | Millisecond-Phased Masking |
| DCP | Deterministic Contextual Projection |
| AXIOM | The Incorruptible Substrate (a pull-only fabric) |

### Identity, behaviour and cognition

| Acronym | Meaning |
|---|---|
| ZeNiX | Zero Exclusion Identity Exchange |
| KIS | Kinetic Identity Signal |
| K-ID | Kinetic Identifier |
| K-BIO | Kinetic Behavioral Input Operation |
| BIOM | Behavioral Input Operating Material |
| KCP | Kinetic Cognitive Profile |
| KCI | Kinetic Cognitive Intelligence |
| KYN | Kinetic Yield Network |
| KDA | Keystroke Dynamics Analysis |
| CMF | Cognitive Multi-Factor |
| XFA | Crossed Factor Authentication |
| PXFA | Parental Crossed Factor Authentication |
| PAS | Parental Approval Signal |
| PDA | Progressive Disclosure Authentication |
| ISTF | Identity-Secured Trust Fabric |
| SEDI | State-Endorsed Digital Identity |
| SPACE | Secure Power of Attorney for Capability-based Execution |
| LCD | Least Capability Dispatcher |
| LCP | Legacy Containment Protocol |

### Resilience and doctrine

| Acronym | Meaning |
|---|---|
| OSD | Ontological Security Doctrine |
| CRI | Cognitive Resilience Immunity |
| CRV | Continuous Resilience Verification |
| CES | Cognitive Entropy Score |
| CCRO | Chief Cognitive Resilience Officer |
| TTSR | Time-to-Incorruptibility Re-establishment metric |
| ISD | Irreversible Systemic Damage |
| ERC | Existential Resource Constraint |
| EFF | Executive Function Failure |
| SPOC | Single Point of Compromise |
| BSI | BlockSmith Digital Dignity Intelligence |

### Working with humans and machines

| Acronym | Meaning |
|---|---|
| IFP | Intent-First Paradigm |
| IRP | Intent Revealed Programming |
| ICS | Intent-Clarity Score |
| ICM | Interpretable Context Methodology |
| MWP | Model Workspace Protocol |
| WAI | Working with AI |
| FVR | Friction to Value Ratio |
| ELI | Explain Like I (am …) |

### Products

| Acronym | Meaning |
|---|---|
| SMD | Secure My Digital (the company); also Secure My Data (the product) |
| SMI | Secure My Identity |
| SMP | Secure My Password |
| SMS | Secure My Systems |
| ALCY | Privacy-first engine for local encryption |
| WACE | Watcher for Automated Certificate Expiry: certificate expiry management and failover |

## Retired names

Names change as ideas mature. If you read one of these in an older article, here is what replaced it.

| Old name | Meaning | Replaced by |
|---|---|---|
| YUP | Yet Unphishable Password | ZeNiX |
| YUM | Yet Unphishable Memorability | ZeNiX |
| YUP | Yet Unphishable Presence | KIS |
| ZM-KIP | Zero-Material Kinetic Identity Pulse | KIS |
| ZETO | Zero Material Token | ZMT |
| ZMP | Zero-Material Protocol | Zero-Material Projections |
| ZMTP | Zero-Material Token Protocol | Zero-Material Token Projection |
| ZTTS | Zero Trust Token Service | Vaulted / vaultless variants (V-ZTTS, VL-ZTTS) |
| IRP | Intrinsic Reference to Parameters | IFP |

## Industry terms we use

The standard vocabulary, for readers who come to us from outside security.

### Cryptography

| Acronym | Meaning |
|---|---|
| AES | Advanced Encryption Standard |
| AEAD | Authenticated Encryption with Associated Data |
| ECC | Elliptic Curve Cryptography |
| DH / DHE | Diffie-Hellman / Diffie-Hellman Exchange |
| ECDH | Elliptic Curve Diffie-Hellman |
| KEM | Key Encapsulation Mechanism |
| HPKE | Hybrid Public Key Encryption (RFC 9180) |
| HKDF | HMAC-based Extract-and-Expand Key Derivation Function (RFC 5869) |
| IKM / PRK / OKM | Input Key Material / Pseudo-Random Key / Output Key Material (the HKDF stages) |
| PBKDF | Password-Based Key Derivation Function |
| DRBG | Deterministic Random Bit Generator (see RFC 6979) |
| XOF | Extendable-Output Function |
| PRP | Pseudo-Random Permutation |
| AXR | Add-Xor-Rotate construction |
| IND-CPA | Indistinguishability under Chosen-Plaintext Attack |
| ITS | Information-Theoretic Security |
| DLEQ | Discrete Log Equality |
| VOPRF | Verifiable Oblivious Pseudorandom Function |
| SSS | Shamir's Secret Sharing |
| VSS | Verifiable Secret Sharing |
| TSS | Threshold Signature Schemes |
| MPC | Multi-Party Computation |
| PSK | Pre-Shared Key |
| PKI | Public Key Infrastructure |
| PEM | Privacy-Enhanced Mail (the key and certificate file format) |
| HSM | Hardware Security Module |
| TLV | Type-Length-Value (a structured binary data format) |
| PQC | Post-Quantum Cryptography |

### Quantum computing

| Acronym | Meaning |
|---|---|
| QPU | Quantum Processing Unit |
| RCS | Random Circuit Sampling |
| XEB | Linear Cross-Entropy Benchmarking |

### Identity and access

| Acronym | Meaning |
|---|---|
| IAM | Identity and Access Management |
| CIAM / WIAM | Customer IAM / Workforce IAM |
| PAM | Privileged Access Management |
| AAA | Authentication, Authorization, Accounting |
| 2FA / MFA | Two-Factor / Multi-Factor Authentication |
| SSO | Single Sign-On |
| IdP | Identity Provider |
| SAML | Security Assertion Markup Language |
| OIDC | OpenID Connect |
| JWT | JSON Web Token |
| SCIM | System for Cross-domain Identity Management |
| SPIFFE | Secure Production Identity Framework for Everyone |
| SPIRE | SPIFFE Runtime Environment |
| RBAC / ABAC / PBAC | Role- / Attribute- / Policy-Based Access Control |
| KYC | Know Your Customer |

### Threats and attacks

| Acronym | Meaning |
|---|---|
| APT | Advanced Persistent Threat |
| BEC | Business Email Compromise |
| RAT | Remote Access Trojan |
| RCE | Remote Code Execution |
| XSS | Cross-Site Scripting |
| CSRF | Cross-Site Request Forgery |
| SQLi | SQL Injection |
| TOCTOU | Time-of-Check to Time-of-Use (attack) |
| DoS / DDoS | Denial of Service / Distributed Denial of Service |
| IOC | Indicators of Compromise |
| TTPs | Tactics, Techniques, and Procedures |
| SPOF | Single Point of Failure |

### Defence and operations

| Acronym | Meaning |
|---|---|
| CIA | Confidentiality, Integrity, Availability |
| SOC | Security Operations Center |
| SIEM | Security Information and Event Management |
| SOAR | Security Orchestration, Automation and Response |
| EDR / NDR / XDR | Endpoint / Network / Extended Detection and Response |
| MDR | Managed Detection and Response |
| MSSP | Managed Security Service Provider |
| DLP | Data Loss Prevention |
| WAF | Web Application Firewall |
| WAAS | Web Application and API Security |
| NGFW | Next-Generation Firewall |
| ZTNA | Zero Trust Network Access |
| SASE | Secure Access Service Edge |
| VPN | Virtual Private Network |
| IPSec | Internet Protocol Security |
| TLS | Transport Layer Security |
| HTTPS | HTTP Secure |
| eBPF | Extended Berkeley Packet Filter |
| OSINT | Open Source Intelligence |
| MISP | Malware Information Sharing Platform |
| Ingress / Egress | Inbound / outbound traffic (from Latin *egressus*, "gone out") |

### Regulation and privacy

| Acronym | Meaning |
|---|---|
| GDPR | General Data Protection Regulation |
| DSA | Digital Services Act |
| PII | Personally Identifiable Information |

### AI and engineering

| Acronym | Meaning |
|---|---|
| NLP | Natural Language Processing |
| NER | Named Entity Recognition |
| BERT | Bidirectional Encoder Representations from Transformers |
| MDP | Markov Decision Process |
| EWMA | Exponentially Weighted Moving Average |
| ADR | Architectural Decision Records |
| AaC | Architecture as Code |
| GRAFCET / SFC | Graphe Fonctionnel de Commande Étape-Transition / Sequential Function Chart |
| SPA | Single Page Application |
| CLI | Command Line Interface |

If a term is missing, or you meet one of ours that this page does not explain, tell us. The list grows with the work.
