---
layout: post
title: "AI Has No Agenda. The People Behind It Do."
date: 2026-12-11 01:00:00 +0100
description: "Scary AI stories hide the humans behind every AI decision. Here is what is really going on, and what we can do about it."
tags: [ai-governance, cybersecurity, ai-agents, risk]
---

This week I saw a post claiming that "millions of AI agents" already talk to each other in a secret language, called "neuralese", to escape our control. It got thousands of reactions. The message was clear: we no longer understand what the machines are saying.

There's one problem. It isn't true.

The idea comes from a scenario called AI 2027, written to imagine what AI might look like in a few years. Its authors present it as a guess about the future. By the time it reached that post, the guess had become a fact.

That happens all the time with AI. In every disaster story, the AI is the villain. But there is always someone behind the curtain: a person using AI, or the fear of AI, to get what they want.

## What this "secret language" really is

Let's look at the technical side for a minute, because it shows how the story gets twisted.

Today, when AI programs work together, they send each other plain text. These messages travel over normal networks. They can be recorded and read by anyone who bothers to turn the recording on.

"Neuralese" describes a different idea. Instead of writing in words, AI programs would pass each other long lists of numbers: their raw "thoughts", before they are turned into words. That would be harder for us to read. But it wouldn't be the AI "inventing a language to hide from us". It would be a design choice, made by the engineers who build these systems, to save time and money.

So even in the scary scenario, a human makes the decision.

## Hiding something is not the same as locking it

I work in cryptography, and this is the part of the story that bothers me most.

A real secret code works because of a key. Without the key, you can't read the message, even if you know exactly how the code works. That's the whole point of encryption.

The AI's "secret language" has no key. The AI that writes the numbers is also the dictionary that explains them. Whoever runs the AI has everything needed to read what it produces. Researchers already have tools that do part of this work: they can look inside an AI and pick out what it is "thinking about".

So why don't we read everything? Mostly by choice. Recording and studying what happens inside an AI costs electricity, memory, storage and time, every time someone uses it. Companies don't pay that price. The AI's inner workings are used and thrown away. We don't look because looking is expensive, not because the door is locked.

The science isn't finished, either. Fully understanding what happens inside an AI is still an open research question. But that's a matter of time and money, not an unbreakable wall. It's like hiding something, not locking it. And whoever owns the system can always find what was hidden.

When someone says "we can't understand what the AI is saying", the honest version is: "the people running it haven't spent the money to find out."

## A machine with no goals, people with plenty

An AI doesn't want anything. It has no ambition, no grudge, no secret plan. It predicts the next words of a text. An AI agent does the tasks someone set it up to do.

Every goal we blame on "AI" belongs to a person or a company:

- **The company** that rushes AI out to cut costs, faster than it can keep it under control.
- **The seller** who says their AI is "so powerful it's dangerous", because fear sells.
- **The big player** asking for strict rules that only the biggest companies can afford to follow.
- **The media** that gets more clicks from the end of the world than from a boring security check.
- **The scammer** using AI to write better fake emails and run frauds at scale.

In each case, AI is a tool, a prop or a scarecrow. It is never the one deciding.

## Why the scary story is so useful

Saying "AI is out of control" has a very convenient side effect: nobody is to blame anymore.

"The algorithm decided." "The AI made a mistake." "The AI did it on its own." These sentences make a person disappear: the one who picked the tool, gave it access, removed the human check and turned off the records to save time.

The scary story also changes what we talk about. If the danger is a super-intelligent machine in the future, we talk about big committees, pauses and grand principles. We stop talking about the real decisions people are making today, people with names, budgets and goals.

And it does real damage:

- **It freezes people.** If the threat is a mind smarter than ours, why bother checking what one AI tool can access?
- **It lets people off the hook.** If the AI "acts alone", nobody set it up or approved it.
- **It wastes money.** Budgets go to panels and reports, while nobody knows which AI tools the company is actually running.
- **It ruins trust.** Cry wolf too often, and nobody listens when a real danger shows up.

To be fair, serious researchers study the long-term risks of AI honestly, and their work is worth reading. But a "what if" scenario is not news. When one spreads without its context, ask yourself who gains from it spreading that way.

## What really goes wrong at work

The problems I see, or hear about from colleagues, all have a person behind them:

- **Too much access.** Someone connected an AI assistant to email, shared files and the accounting system with full admin rights, "so it would just work".
- **Hidden instructions.** Someone hid orders inside a document, a web page or an email, and the AI followed them as if they came from its user. No secret language: plain text that nobody checked.
- **Leaked data.** Someone pasted contracts, payslips or source code into a public chatbot, because nobody had set clear rules.
- **No records.** Someone decided record-keeping could wait. Now nobody can say which AI did what, with which data, or on whose behalf.
- **Blind trust.** Someone copied a wrong but convincing answer into a report, a quote or a security setting.

None of this needs a super-intelligence. It only takes people chasing their goals faster than they think about the consequences.

## How to spot a staged story

Next time you read a scary headline about AI, ask a few simple questions:

1. **Where does it come from?** A study, a real incident report, or a repost of a repost?
2. **Is it a guess or a fact?** "Could", "might" and "by 2027" don't mean "has happened".
3. **Who is doing the action?** If the sentence says "the AI decided", look for the person who was left out.
4. **What is being asked for?** Money, new laws, a product, attention? That tells you whose goal the story serves.
5. **What would I change tomorrow?** If the answer is nothing, it's opinion, not a risk.

## Putting people back in the picture

Once you see that people are behind every AI story, the question changes. It's no longer "what will AI do?" It's "who is using it, for what, with what access, and who is responsible?"

That question has practical answers. Most of them are things security teams already know how to do:

1. **Make a list** of every AI tool in use, approved or not, and name a person responsible for each one.
2. **Limit access.** Give each AI tool only the access its job needs, through its own account, never someone's admin account.
3. **Keep records** of what AI tools do and say, in a readable form, and keep them long enough to be useful.
4. **Keep a human in charge** of anything that can't be undone: payments, deletions, emails to the outside, changes to settings.
5. **Don't trust what comes in.** Treat every document, email or web page as possibly hiding instructions, even when an AI passes it along.
6. **Test it.** Try to trick your own AI tools on purpose, the same way you test your other systems for weak spots.
7. **Read claims about AI like a sales pitch.** Who is talking, and what do they gain?

None of this is exciting. It's basic security and good management. It's also exactly what most companies are missing.

## In closing

AI isn't escaping us through a secret language. It does what we allow it to do, for the goals of the people who run it, while others gain from keeping us scared.

The Hollywood scenario does have a director. It isn't the machine.
