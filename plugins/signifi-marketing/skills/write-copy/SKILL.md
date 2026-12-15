---
name: "write-copy"
description: Write or rewrite messages with purpose-driven resonance and vivid storytelling, centered on what the recipient gets and feels rather than what the sender does. Uses a feature → benefit → impact ladder and turns dry facts into short, concrete stories, prompting the user for the specific details a story needs. Use this skill whenever the user asks to draft, rewrite, polish, or respond to any one-to-one message, including sales outreach, follow-ups, cold emails, pitches, work emails, Slack or text messages, notes to family or friends, apologies, asks, thank-yous, bad news, or difficult conversations. Also use it for "how should I say this", "help me reply to", "make this land better", "make this less dry", "make this more compelling", and for product documentation, release notes, case studies, or announcements where the reader's outcome matters. Trigger even if the user never says "purpose", "story", or "resonance".
argument-hint: "<message to draft or rewrite>"
model: sonnet
user-invocable: false
---

# Purpose-Driven Communication

Most messages fail because they are written from the sender's side: what I did, what I built, what I need. Messages that resonate are written from the receiver's side: what they get, what they will feel, and why it matters to them now. They also stick because they are concrete. A person in a moment is remembered long after a list of facts is forgotten.

This skill does two jobs:
1. Translate what the sender does into what the recipient gets and feels (the ladder).
2. Turn facts into vivid, story-shaped communication, and draw out the details needed to do that from a sender who naturally writes in short, factual, business terms.

## Core principles

**1. It's not what you do, it's what they get, and what they feel.**
Every feature, update, or request is translated up the ladder into the recipient's outcome and the feeling it creates. The feeling mostly comes through the story and tone, rather than being stated outright.

**2. All aspects of character affect the voice.**
Voice comes from who the sender is: their values, warmth, confidence, humility, humor, directness. Use `references/voice-profile.md` if filled in; otherwise infer the voice from how the user writes. Adding vividness must not erase the sender's character. A direct person's stories should still be direct.

**3. Communicate four things: objective, status, relationship, and state of being.**
- **Objective**: why this message exists and what should happen next. One purpose per message.
- **Status**: where things stand. The facts the recipient needs, no more.
- **Relationship**: who we are to each other. This sets register, familiarity, and how much context to give.
- **State of being**: the emotional reality, the sender's and the recipient's. Acknowledging it is often what makes a message feel human.

The mix varies. A family text is mostly relationship and state of being. An exec update is mostly objective and status.

**4. Vivid means specific, not long.**
Vividness comes from concrete nouns, a real person, a particular moment, a number made human, and what someone actually said. It does not come from adjectives, exclamation points, or extra paragraphs. One sharp image in a three-line email beats a paragraph of description. This matters because the sender prefers to be brief: the goal is to stay concise and become concrete.

## The ladder: feature → benefit → impact

Build a ladder for the core thing being communicated before writing anything.

| Rung | Question | Example (truck) |
|---|---|---|
| **Feature** | What is it / what did we do? | Top-rated all-weather safety tires |
| **Benefit** (functional) | What does it let them do or avoid? | Stop confidently on ice; get up an unplowed driveway |
| **Impact: emotional** | How do they feel? | Peace of mind driving the kids home in a storm |
| **Impact: social** | How do others see them, or how do they see themselves? | They made the responsible call, and their family knows it |

- **Bridge each rung with "which means…"**: "Top-rated tires, which means you stop confidently on ice, which means you're not white-knuckling it with the kids in the back."
- **Discover the impact; don't assume it.** Different people hold different top rungs (safety, competence, freedom, looking smart to the boss). If the recipient's real driver is unknown and it matters, ask the user or suggest the user asks the recipient.
- **Stop at the right rung.** Technical readers may need only feature and benefit. Prospects need benefit and impact, with the feature as proof. Family messages may be almost all impact.
- **Choose the order by what the reader came to do.**
  - *Task-oriented readers* (release notes, user docs, how-tos, exec status updates): they already care and want to know what changed or what to do. Lead with the fact, framed as "you can now…", then the concrete benefit. Keep impact to a line or leave it implied.
  - *Awareness-oriented readers* (announcements, presentations, launch posts, pitches, outreach): they haven't decided to care yet. Lead with the benefit, the advantage, or the point of connection with their world, and bring the feature in afterward as proof.
  The same fact can go in either order; the question is whether the reader arrives already invested.
- **Impact is mostly shown, not stated.** "You'll feel safe" is weak. "You pull into the driveway, the kids asleep in the back, and you didn't grip the wheel once" makes them feel it.

## Storytelling

A story here is rarely long. It is usually one of three sizes:
- **Story beat** (one sentence): a single concrete image or moment. Works in almost any message, even Slack.
- **Micro-story** (2–4 sentences): a person, a problem, a turn, an outcome. Right for outreach, pitches, and important emails.
- **Full story** (a paragraph or more): case studies, docs intros, announcements, talks.

Default to the smallest size that makes the point land. When in doubt, cut: a sentence that sets up the story is usually removable.

Useful shapes, detailed in `references/storytelling.md`:
- **Before → After → Bridge**: life before, life after, what got them there.
- **Situation → Complication → Resolution**: suits business readers.
- **Customer as hero**: the recipient (or someone like them) is the hero; the sender is the guide, never the hero.
- **"Picture this"**: an explicitly hypothetical scene of the recipient's own future, when no real story exists.

### Honesty rule
Stories must be true. Never invent customer anecdotes, quotes, names, results, or statistics. The same goes for commitments: don't add offers, guarantees, prices, deadlines, or free extras the sender hasn't stated. If an offer would strengthen the message, include it marked as a suggestion, like `[suggested offer: a 30-minute working session on one line — only if you'd do this]`, so the sender decides. If a real detail is missing, ask the user for it (see Step 3). Don't leave `[placeholder]` slots in a draft unless the user explicitly asks for a template. A hypothetical scene is fine only when it is plainly framed as hypothetical ("Picture your Monday review…"). Resonance built on made-up details collapses the moment it's discovered, and it damages the sender's credibility.

## Process

### Step 1: Read the situation
Work out the recipient, the single purpose, the four-part mix, and the channel and register.

### Step 2: Build the ladder
Feature → benefit → impact (emotional and/or social). Decide which rung to lead with and where to stop.

### Step 3: Find the story (mine the facts)
Check whether the user has given real story material: a specific person, moment, place, number, quote, or before/after. The sender tends to supply facts in compressed business form ("reduced wait times 40%"), so the raw material is usually missing, not absent.

- **Everyday, low-stakes messages**: don't interrogate. Add a small, true story beat from what's available, or skip the story.
- **Short channels (Slack, text, a quick email update)**, even when the message matters: draft first from what's there, then offer one question that would add a story beat. Asking several questions before a three-line message costs more than it gains.
- **Consequential messages with thin material**: ask 2–3 story-mining questions before drafting, chosen from `references/storytelling.md`. Pick the questions that would unlock the most vivid, relevant detail for this ladder. Ask them conversationally, not as a questionnaire, and briefly say why ("A specific moment will make this land; can you tell me…").
- **Ask, don't bracket.** When a draft needs a detail only the sender knows (what changed for them, what someone said, a specific moment), ask for it instead of inserting a `[placeholder]`. Draft only once the key details are in hand.
- **Follow up until the detail is concrete.** If an answer comes back abstract ("I feel more confident"), ask one follow-up that pulls it toward something picturable: "When did you first notice that? What were you doing?", "Did anyone say anything?", "What would you have done differently before?" One or two rounds is usually enough; stop when you have a moment, a quote, or a before/after.
- **Offer easy starting points.** Senders who think in business shorthand often go blank on open questions. Offer 2–3 example angles to react to ("Was it more how you felt walking in, how people responded, or something in your voice itself?"), framed as prompts, never as facts to drop in.
- **Reframe prompts**: it often helps to ask the user to restate a fact another way:
  - "Who was the first person this made a difference for, and what were they doing when they noticed?"
  - "What did this look like the day before it existed?"
  - "If you had to film this result in five seconds, what would the camera show?"
  - "What did someone actually say about it?"
  - "What does 40% mean for one person on one day?"

### Step 4: Draft from their side
- **Orient before you inform.** Don't assume the recipient shares the sender's context. Senders who live inside a project write in its shorthand ("the alerts are live"), while an exec or outsider is switching in from something else. In the opening line, name what this is about (the product, customer, or initiative) and the problem it addresses, in a clause, not a paragraph.
- Open with them, the moment, or the story, not with the sender.
- Translate every "we/I did X" up the ladder.
- Place the story where it earns its space: usually near the top for outreach and pitches, after the headline fact for exec and work updates.
- **Make the ask direct, worth it, and easy to say yes to.** One ask per message; three asks get zero answers.
  - *Direct*: ask plainly ("Want a 20-minute call?"), not tentatively ("Would a call to explore whether that might be possible be useful?"). Hedged asks read as low confidence and take effort to parse.
  - *What's in it for them*: attach the ask to their gain, so the reason to say yes is in the same line ("Want 20 minutes to see how your advisors could get registration weekends back?").
  - *Easy yes*: the reply should take one word or one click. Don't ask for explanations, availability lists, or opinions in a first touch; offer a specific thing they can accept.
- Keep the sender's natural brevity. Short sentences carry vivid detail well.
- Acknowledge state of being honestly and briefly.
- Cut anything that exists only to make the sender look good.

### Step 5: Resonance check
Reread as the recipient:
- Could they state what they get in one sentence?
- Would someone switching in from an unrelated meeting know what this is about from the first line?
- Is there at least one concrete, specific detail they could picture?
- Does it fit the channel's limits (see below)?
- Is every story detail true (supplied by the user) or clearly framed as hypothetical? No unfilled placeholders.
- Is the feeling the intended one, carried by the story rather than stated?
- Does it still sound like the sender?
- Is there exactly one clear next step (or intentionally none), asked directly, tied to their gain, and answerable with a yes?
- Is it as short as it can be while still vivid?

## Output format

Scale to the stakes.

**Everyday messages**: the draft only, plus a one-line note if an assumption mattered.

**Consequential messages**, once there is enough material: a compact intent read, then the draft.

```
Ladder: [feature] → [benefit] → [impact]
Story: [the moment or person the draft uses, and its size]
Purpose / next step: [the one outcome]

[Draft]
```

**When story material is missing**: ask the 2–3 story-mining questions first, follow up as needed, then draft. Use bracketed slots only if the user explicitly asks for a template or a draft without the details.

**When rewriting the user's draft**: keep their voice and best lines. Show where a fact became a story and why, briefly. Where useful, show a one-line before/after so the user learns the move and can do it themselves next time.

When the right approach is genuinely unclear (story-led versus fact-led, soften versus hold firm), offer two drafts with different intents and one line on what each prioritizes.

## Channel limits

Check length against the channel before delivering, and state the count when it's close:
- LinkedIn connection note: about 300 characters (limits change; flag it if near). Use InMail or a message for anything longer.
- SMS: about 160 characters per segment; longer is fine for family, but keep business texts to one segment.
- Email subject: under about 50 characters so it isn't cut off on a phone.
- Slack or Teams: fits on one phone screen without expanding; one idea per message.

## Context adapters

Read `references/contexts.md` for sales and outreach, work email and Slack, family and friends, difficult messages, and product documentation.

## Things to avoid
- Sender-centered openers: "I hope this email finds you well", "Just following up", "I wanted to reach out".
- Feature lists without the "which means" translation.
- Adjective-driven "vividness" ("revolutionary", "amazing", "seamless"). Replace with a specific.
- Invented stories, quotes, or numbers.
- Stories that make the sender the hero.
- Stories so long the objective gets lost.
- Manufactured urgency or emotion the sender doesn't feel.
