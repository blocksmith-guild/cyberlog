---
layout: post
title: "The Riemann Hypothesis Will Not Break RSA. Your Password Database Will."
date: 2026-12-11 02:00:00 +0100
description: "A proof about prime numbers will not break encryption. Quantum computers may, one day. Stored secrets are the threat today."
tags: [cryptography, post-quantum, rsa, pki, authentication]
---

Some people say this: "The Riemann Hypothesis is proven. Factoring will collapse. RSA, online banking and certificates will stop working."

Do not panic. But look at the correct threat.

In this article, I explain three things. First, why a proof about prime numbers does not break encryption. Second, what can break it, and when. Third, what the real danger is today, and it is not mathematics.

## A short reminder: how RSA works

RSA is one of the systems that protects the web. It uses one simple fact.

It is easy to multiply two large prime numbers. It is very hard to do the opposite: to take the result and find the two primes again. This opposite operation is called *factoring*.

Your public key contains the product. Your private key depends on the two primes. If an attacker can factor the product, the attacker has your private key.

So the question is not "Can we find primes?" The question is "Can we split a product into its primes?"

## Riemann is a map, not a weapon

The Riemann Hypothesis tells us how the primes are spread out among the other numbers. We already knew that they follow a pattern. Mathematicians used this assumption for a hundred years. A proof makes the assumption certain. A proof does not give us an algorithm.

RSA does not need primes that are hard to find. Your laptop finds two large primes in milliseconds when it makes a key. RSA needs a product that is hard to split into its two primes. Riemann does not change that.

A fast way to factor would also not be "a P = NP moment". Nobody has shown that factoring is one of the hardest problems in that class (NP-complete). Factoring can become easy while the other hard problems stay hard.

In short: a proof of Riemann would be a great day for mathematics, and a normal day for your bank.

## The real threat, and its timeline

A quantum computer can break RSA and elliptic curves with Shor's algorithm. Elliptic curves protect most modern connections, so this is serious.

But the computer must be very large. The best current estimates need hundreds of thousands, up to about a million, physical qubits. These qubits must be stable enough for error correction. The computer must run for approximately one week to break one key. Today's machines are very far from this. I expect 7 to 10 years, or more.

Quantum physics will improve. Cryptography will also improve. The race has only started.

### "Harvest now, decrypt later"

An attacker records your traffic today and decrypts it in the future, when the quantum computer exists. This is a real risk for data that must stay secret for many years: health data, state secrets, long contracts.

But look at what the attack needs. It needs a classical public key in the recording. Shor's algorithm cannot start without one.

So use a pre-shared symmetric key, or ML-KEM (the new post-quantum standard, FIPS 203) for the key exchange. Then the recording contains no classical public key, and the attacker has nothing to attack.

## Treat TLS like the old http://

TLS is the technology behind the padlock in your browser. Before the web had a padlock, we did not send keys over the network. We sent them by phone or by post. The network carried only the encrypted data.

Banks still do this in 2026. Your PIN and your activation code arrive in a letter.

This model still works:

1. Send the key on a separate channel.
2. Encrypt the data end to end with a symmetric cipher such as AES-256.
3. Let the network be hostile.

A quantum computer that reads the network sees only ciphertext. Symmetric ciphers do not have the weakness that Shor's algorithm uses.

## "But you cannot send a letter to every stranger"

That is true. But would you give your keys to a stranger in real life? No. First you check who they are. After that check, they are not a stranger.

Public-key cryptography does not remove this step. ML-KEM gives you a shared secret with *a* person. It does not tell you *who* that person is.

### The root problem

On the web, certificate authorities (CAs) do that job. A CA is a company that signs a certificate to say "this key really belongs to this website". Your browser trusts a short list of root CAs, and everything else depends on them.

But every CA signs with RSA or elliptic curves. A quantum computer breaks both. With that computer, an attacker can forge a root signature. Then the attacker can be any website.

All trust comes from one root. When the root breaks, all the trust breaks.

### We do not need a quantum computer to see this

In October 2026, researchers found weak keys at eMudhra, an Indian CA. All major browsers trusted eMudhra. Some of its intermediate CA keys were only a few bits long. One private key was the number 4. eMudhra said that a defective script made the keys.

The weak keys were elliptic-curve keys (P-384), a strong and modern algorithm. The mathematics was fine. The script that handled the keys was not.

One script was enough to put the trust of billions of devices at risk. No mathematics, no quantum computer. Just a mistake in a place that everybody trusts.

## Trust that people build

What stays safe? Trust that people make themselves.

People who met, or who checked each other on a separate channel, confirm each other's identity (see also: meeting in the desert). This is how trust worked before the internet, and it still works.

Hash-based commitments and hash-based signatures record this trust. The standard names are SLH-DSA (FIPS 205), LMS and XMSS (NIST SP 800-208).

Why hashes? A hash function turns any data into a short fingerprint that cannot be reversed. Quantum computers do almost no damage to hash functions. Grover's algorithm cuts their strength in half. A longer hash gives that strength back.

Public keys did not solve the identity problem. They only hid it behind a root that will not last.

## What I do

- **I use symmetric cryptography first.** AES-256 and SHA-3 stay safe against quantum computers.
- **I use hash-based signatures** (SLH-DSA, LMS) when data must stay authentic for a long time.
- **I stop giving out public keys.** I use a classical public key only when there is no other way. For key exchange, I use ML-KEM (FIPS 203).

## The uncomfortable part

Strong post-quantum cryptography is not sufficient.

Attackers almost never break the cipher. They go around it. They steal what you keep:

- password hashes,
- key vaults,
- session tokens,
- API secrets.

Now AI lets them do this at scale. AI writes better phishing, tests stolen passwords faster and searches leaked data in minutes.

For thirty years, we made better locks for vaults full of secrets. Maybe the problem is the vault.

## Stop keeping secrets

At BlockSmith, we make oracleless, vaultless authentication. The server keeps no secret and no verifier. An attacker has nothing to query, copy or crack.

A quantum computer cannot factor a key that does not exist. A breach finds nothing to steal.

**Do not only make secrets harder to steal. Stop keeping them.**

Do you protect identities, credentials or critical infrastructure? Ask yourself this question: if an attacker gets into your servers tomorrow, what will they find?

Then ask us for a demo.

---

## References

- NIST FIPS 203, ML-KEM (Module-Lattice-Based Key-Encapsulation Mechanism)
- NIST FIPS 205, SLH-DSA (Stateless Hash-Based Digital Signature Algorithm)
- NIST SP 800-208, Recommendation for Stateful Hash-Based Signature Schemes (LMS, XMSS)
- eMudhra: [Statement on Recent Certificate Security Incident](https://emudhra.com/en/post/certificate-security-incident)
- Help Net Security: [eMudhra security blunder left trusted CA signing keys exposed to anyone](https://www.helpnetsecurity.com/2026/10/21/emudhra-certificates-private-keys-compromised/) (21 October 2026)
