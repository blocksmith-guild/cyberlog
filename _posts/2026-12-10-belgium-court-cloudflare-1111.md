---
layout: post
title: "Belgium's Court Sends a Message to Cloudflare: The Internet Does Not Belong to You"
date: 2026-12-10 14:00:00 +0100
description: "Cloudflare will switch off 1.1.1.1 in Belgium rather than obey a court's DNS-blocking order. Whatever you think of DNS blocking, no infrastructure provider should be beyond the reach of the law."
hero_bg: background-dagod.jpg
tags: [internet-governance, dns, cloudflare]
---

Cloudflare has announced that from 2 January 2027 its public DNS resolver, 1.1.1.1, will stop answering queries from Belgium. The company prefers to leave rather than apply a Belgian court order to block pirate sports-streaming sites.

I welcome the Belgian court's decision. Not because DNS blocking is a good tool (it often isn't) but because the case asks a question that goes far beyond piracy or football rights: **who controls the infrastructure of the Internet, and who gave private companies the authority they now exercise over it?**

## What the court decided

In March 2025, the French-speaking Commercial Court of Brussels, acting on a request from the sports broadcaster DAZN and the rights holder The 12th Player, ordered Cloudflare, Google and Cisco to stop resolving more than a hundred allegedly infringing domains through their public DNS resolvers, under penalty of €100,000 per day. The three companies challenged the order. On 20 August 2026 the court upheld the DNS-blocking requirement and gave them three months to comply.

Cisco had already pulled its OpenDNS service out of Belgium once, in 2025, and has said it will appeal. Cloudflare has appealed too, and in the meantime will make 1.1.1.1 return an error to Belgian users. It argues that country-specific filtering would require changes to a resolver built to be unfiltered, and that DNS blocking is ineffective and disproportionate. Its WARP and Zero Trust products are not affected.

This is not the first such exit: Quad9 left France in 2024 under a similar order.

## The uncomfortable history of 1.1.1.1

I have never been comfortable with how 1.1.1.1 came into service.

The address sits in 1.0.0.0/8, a block that IANA held back for decades and only allocated to APNIC in 2010. In the meantime, network equipment makers, software vendors and administrators had treated addresses like 1.1.1.1 as if they would never be routed: hardcoded in captive portals, used as placeholders, used inside private networks. None of this was ever an official designation, but the uses were real, and APNIC's own measurements showed enormous volumes of stray traffic hitting these addresses.

In 2018 Cloudflare and APNIC entered a research agreement and Cloudflare launched its resolver on 1.1.1.1. The compatibility problems that followed were foreseeable, and both parties knew about the unusual traffic.

Having the administrative right to use an address does not make every consequence of using it acceptable.

## Private gatekeepers

My concern goes well beyond DNS. Cloudflare can sit between Internet users and the websites they visit at several layers at once:

- its public resolver decides how domain names are resolved for those who use it;
- its reverse proxy and CDN sit between visitors and website servers;
- its TLS termination means it handles decrypted traffic for every site behind its proxy;
- its security and traffic-management services decide which requests get through.

Each of these is a legitimate service. Concentrated in a handful of companies, they become a structural problem. The Internet was designed as a distributed network, and its resilience depends on not relying too heavily on any single intermediary. As a security engineer, I would call it what it is: a concentration of risk, and of power, that deserves far more public scrutiny than it gets.

## No sovereignty without control of your own communication

There is a deeper issue here than piracy: sovereignty.

A country cannot call itself sovereign if an untrusted party, in practice a foreign one, controls its internal communication.

DNS is where nearly every connection starts. Before a citizen reaches their bank, a hospital, a ministry or a colleague down the street, a resolver is asked where to go. Whoever runs that resolver sees the question, decides the answer and can stop answering at will.

When a user in Brussels looks up a Belgian website hosted in Belgium, that lookup should not depend on the goodwill, the commercial strategy or the legal obligations of a company headquartered in another country. Cloudflare is subject to United States law. Its decisions about Belgium are made outside Belgium.

Cloudflare's announced withdrawal proves the point. A foreign company can decide, on its own schedule, to switch off part of the way a nation's people reach each other. Today the reason is a court order it disagrees with. Tomorrow it could be a foreign government's request, a sanctions regime or a business decision.

That is not a resilient arrangement. It is a dependency.

## Accountability is not censorship

I am not arguing for indiscriminate censorship or for giving governments a blank cheque over DNS. DNS blocking is easy to circumvent, often ineffective, and can cut off legitimate access. Court orders must be transparent, proportionate, technically informed and open to appeal — and this one is being appealed, as it should be.

But the opposite extreme is just as dangerous: multinational infrastructure providers deciding for themselves which legal obligations they find technically acceptable, and withdrawing a service from a whole country when they don't.

There is an irony here. Cloudflare entered the public DNS market on an address whose legacy use it asked the rest of the network to absorb. Today it says adapting its own infrastructure to a national court order is asking too much. The two situations are legally and technically different, but they share a question: who bears the cost when one global provider's infrastructure choices collide with everyone else's?

**Private technology companies should not be above the law because their infrastructure has become important.** A company that chooses to operate an essential service in a jurisdiction accepts that its activities answer to that jurisdiction's courts. Technical importance is not a substitute for accountability.

## Why I applaud the Belgian court

The Belgian court has challenged the assumption that global technology companies can run critical Internet services without answering to national institutions. That should open a wider debate:

- Who is accountable when a DNS provider makes a website unreachable, or makes every website unreachable for an entire country?
- Who weighs the consequences when a global provider changes the behaviour of an address that devices worldwide relied on?
- Who protects network operators and users when essential infrastructure is concentrated in private hands?

The Internet is not the property of Cloudflare, Google, Cisco or any other company. It is shared infrastructure, built over decades by engineers, researchers, institutions, network operators and users, and it must stay accountable to all of them.

**I applaud Belgium for bringing this into a courtroom: not because every DNS-blocking order is right, but because no company should be beyond legal accountability simply because it has become part of the Internet's plumbing.**

If you use 1.1.1.1 in Belgium, switch to another resolver before 2 January, and consider whether so much of your own infrastructure should depend on a single provider.

## Sources

- Cloudflare: [Cloudflare's forced withdrawal of 1.1.1.1 from Belgium](https://blog.cloudflare.com/1111-withdrawal-from-belgium/), the company's own account
- TorrentFreak: [Court Upholds Belgian Pirate DNS Blocking Order, OpenDNS Exit Looms](https://torrentfreak.com/court-upholds-belgian-pirate-dns-blocking-order-opendns-exit-looms/), on the August 2026 ruling
- TorrentFreak: [OpenDNS Quits Belgium Under Threat of Piracy Blocks or Fines of €100K Per Day](https://torrentfreak.com/opendns-quits-belgium-under-threat-of-piracy-blocks-or-fines-of-e100k-per-day-250416/), on the original 2025 order
- Lawyerd: [Brussels DNS blocking decision](https://lawyerd.net/news/brussels-dns-blocking-dazn-google-cloudflare-opendns/), legal reporting on the dispute
