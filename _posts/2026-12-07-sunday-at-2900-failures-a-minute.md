---
layout: post
title: "Sunday at 2,900 Failures a Minute: Machine-Led Attacks Have Arrived, and Here Is the Cure"
date: 2026-12-07 20:00:00 +0100
description: "Autonomous attack agents compress intrusions to under three hours. Zero-Material security and Asymmetric Friction remove the secrets worth stealing and starve the feedback loop."
hero_bg: background-bagyc.jpg
tags: [zero-material, pam, machine-led-attacks]
---

Picture a quiet Sunday afternoon. Offices are empty. Security teams are running on skeleton staffing. Everyone assumes nothing dramatic can happen before Monday morning.

Except on the other side of the wire, nobody is sitting at a keyboard.

A counter starts spinning at **2,900 failed login attempts per minute**. The software hitting the door does not get tired, does not take weekends off, does not get frustrated when a door stays shut. It reads the response, adjusts its next move, and fires again, running parallel subtasks across targets while compressing intrusions from first reconnaissance to administrator access in **under three hours**.

That is no longer a theoretical warning. Across late summer and autumn 2026, open-source autonomous penetration-testing agents (led by frameworks such as Artex) moved from developer repositories into real-world campaigns spanning financial institutions, supply-chain cloud connectors, software engineering accounts, and enterprise infrastructure worldwide. One operator, one console, continuous loops, and no human bottleneck.

When an attacker operates at machine tempo, waiting to spot the intrusion after it starts is already too late.

---

## Why Traditional Defenses Lose the Tempo War

Most security stacks were built around two assumptions that machine-led agents break immediately:

* **Static secrets stay valuable too long:** A single leaked password, exposed API token, or compromised service credential can be replayed across hundreds of targets in minutes before manual revocation catches up.
* **Systems leak clues during trial and error:** Slightly different error responses, account-existence hints, or uneven response times give automated loops signal they can refine.
* **Human-paced escalation lags behind machine bursts:** Even a sharp analyst cannot manually triage thousands of rapid-fire attempts per minute on a Sunday.

When an attack runs 24/7 with zero fatigue, defenders cannot win by merely raising more alerts. The architecture itself has to change.

---

## The Cure: Zero-Material Security + Asymmetric Friction

At **BlockSmith** (`[https://blocksmith.digital](https://blocksmith.digital)`), we built the cure around a simple premise: **remove the secret material worth stealing, starve the feedback loop, and shut the door harder when risk spikes.**

### 1. Zero Stored Secrets, Immediate Wiping

Instead of leaving static password hashes or centralized secret vaults sitting around as high-value targets, authentication relies on on-the-fly key derivation, combining stretching (`Argon2` with `salt`), extraction (`HKDF` mixing `seed` with remote `VOPRF` entropy via `oprf.ch` and `pepper`), and decoupled anchors (`vault.json` separated from `anchor.json`). Sensitive buffers are wiped from memory immediately after use. Even if an attacker compromises an adjacent component, there is no central treasure chest waiting to be drained.

### 2. Oracleless Responses With Uniform Latency

Every verification path runs in constant time and finishes on a uniform wall-clock floor. Whether a username exists, a secret is wrong, or a high-risk lock triggered, the external outcome and timing window stay uniform, denying automated agents the timing or status oracle they use to steer their next attempt.

### 3. Asymmetric Hit-Rates: Low FNR Normally, High FNR Under Attack

Most security systems force a painful compromise between locking out real users and letting automated probes through. We flip the curve dynamically based on risk:

* **Normal, low-risk sessions:** Keep False Negative Rate (FNR) low so legitimate users with normal cadence and baseline velocity get through cleanly, with cryptographic checks keeping False Positives (FP) bounded near zero.
* **High-velocity bursts or anomalous behavior:** Push **FNR high**, rejecting access even if the exact right credential is submitted. If a script fires thousands of attempts or injects a secret mechanically without human cadence, the door stays shut.

### 4. Non-Static Biometrics at System Prompts (`pam_zmp.so` + `zmp-authd` + `zmp-askpass-agent`)

Through a lean PAM module (`pam_zmp.so`), a local verification daemon (`zmp-authd`), and a `systemd` password agent (`zmp-askpass-agent`) that hooks into `/run/systemd/ask-password/` without patching `systemd`, organizations can protect both logins and system-wide passphrases using live keystroke dynamics alongside Zero-Material derivation. A scripted or pasted secret lacks real human typing dynamics, so even a valid passphrase hits a closed door under elevated risk.

---

## What Changes for Security & Engineering Leaders

You do not need to rip and replace your entire identity stack overnight to start shifting the odds:

* **Start in audit mode:** Measure baseline behavior and false-positive/false-negative curves on real traffic before flipping enforcement.
* **Lock the high-leverage chokepoints first:** Gate `sshd`, `sudo`, bastion hosts, and system-wide prompts where lateral movement and privilege escalation begin.
* **Treat every auth boundary as a silent sink:** Give autonomous loops zero feedback, zero stored keys to exfiltrate, and high friction the moment machine tempo appears.

Machine-led attacks are already here, and they do not wait for business hours. The cure is building authentication that refuses to leak signal, refuses to hoard secrets, and locks down automatically when the tempo turns inhuman.

Are you seeing automated credential bursts or non-human login patterns hit your perimeter yet, and where do you think traditional auth still gives attackers too much signal?

#Cybersecurity #InfoSec #ZeroMaterial #Authentication #AppSec #LinuxSecurity #AIInSecurity
