---
type: system
title: Think first (why the vault works this way)
---
# Think first

AI can raise the quality of what you hand in while lowering your ability to do or judge that work yourself. Miles Cranmer's talk [How to Avoid AI Brain Rot](https://www.youtube.com/watch?v=uXC7OuCas2Q) makes this case for students and researchers: use AI to extend your abilities, not to replace your thinking; keep the struggle when you are learning; delegate only what you can check; and before relying on AI output, make sure you could explain it, defend it and spot its likely mistakes.

This vault turns that advice into structure, so you don't have to rely on willpower. The AI does the bookkeeping that used to eat your week; the parts that build judgment stay yours, and the templates leave room for them.

## Who does what
| You keep (the thinking) | The AI does (the plumbing) |
|---|---|
| The question and the falsifiable claim: what result would prove you wrong | Creating the notes, IDs, links and board cards |
| Judging evidence: changing a claim's status and confidence | Filling experiment fields, drafting the Evidence-log line for you to accept |
| "In my own words": what a result means and how it could be wrong | Code under tests, starting from a public example; plots before any claim |
| Choosing what to read (3 of 5 candidates a week) | Searching new papers, writing the digest, moving cards |
| Answering the theory self-test before opening the answers | Writing the recap and the questions |
| Decisions, and the week's top 3 | Drafting the weekly review from git and note changes |
| Learning: trying first | Quizzing you, one question at a time, with hints, not answers |
| Deciding which lesson becomes a rule | Reading every rule before work, logging recurrences |

## Where the vault enforces it
- **Claims before runs.** No experiment without a claim that says what would refute it ([[how-i-work]] step 1). A vague "see if it helps" stays an idea.
- **Owner-only fields.** Agents never change a claim's `status` or `confidence` on their own, and leave "In my own words" in every experiment empty ([[AGENTS]]).
- **Ask, don't fill.** Where a claim or plan is underspecified, the agent marks `[NEEDS CLARIFICATION: …]` and asks you, instead of guessing a threshold or a baseline (borrowed from GitHub's [Spec Kit](https://github.com/github/spec-kit) clarify step).
- **Explain and defend.** An experiment is not done until its "In my own words" section is written by you.
- **A lint keeps the promises.** `90-System/lint/vault_lint.py`, run in the weekly review, reports one-way claim/experiment links, experiments done without your own words or a commit, claims moved without a dated evidence line, and open clarification markers.
- **Retrieval practice.** The literature watch's theory recap asks three questions with folded answers; the canon list brings foundations back on a rotation.
- **Independent checks.** A theorem in the results dictionary becomes verified (V) only after two independent readings agree.
- **Lessons become checks.** A lesson is `open` while it depends on memory and `encoded` once a test, assert or template guard enforces it.

## Evidence behind it
These studies were collected in a viewer's [reading list for the talk](https://github.com/brandonlovejoy/cranmer-ai-brain-rot-sources); read them yourself before quoting them.
- Bastani et al. (2025), *PNAS*, [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122): unrestricted AI raised practice scores and lowered scores on a later test without AI; a tutor with safeguards avoided the loss.
- Shen & Tamkin (2026), Anthropic, [How AI assistance impacts the formation of coding skills](https://www.anthropic.com/research/AI-assistance-coding-skills): developers who used AI scored lower on an immediate comprehension quiz.
- Doshi & Hauser (2024), *Science Advances*, [Generative AI enhances individual creativity but reduces the collective diversity of novel content](https://doi.org/10.1126/sciadv.adn5290).
- Deslauriers et al. (2019), *PNAS*, [Measuring actual learning versus feeling of learning](https://doi.org/10.1073/pnas.1821936116): active work teaches more even when it feels like less.
- Roediger & Karpicke (2006), *Psychological Science*, [Test-enhanced learning](https://doi.org/10.1111/j.1467-9280.2006.01693.x): testing yourself beats rereading.
