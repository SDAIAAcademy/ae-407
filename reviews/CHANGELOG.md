# Changes

## 2027.7.2 (2026-12-24)

No outcome, slide id, lab, data or question changed.

- Capstone notes: the Expert level is named as the badge's, not the track's.
- Capstone notes: say the deadline of the follow-up task aloud as a date.

## 2027.7.1 (2026-12-24)

No slide, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Specialists". Who the course is for has not changed.

## 2027.7.0 (2026-12-22)

- Lab 3.2, risk R09: the evidence says that the supplier updates the model about twice a year, as the agent's brief does. It said "one update last year". The reviewers' scores stay.

## 2027.6.0 (2026-12-20)

The course promises only what it has. No slide id, checkpoint key, outcome, lab or data file changed.

- The supervised check of Day 1 is no longer promised, because the course has no paper for it. Its 20% goes to the other two parts in proportion: the repository is now 75% of the course mark and the live defence 25%. The points inside the rubric stay, and so does passing: 70% overall and at least 60% on the rubric.
- Changed in the pre-work sheet, the labs README, the trainer notes of the capstone, and the notes of `title` and `next` (day 1) and `rubric` (capstone). AI stays off in Lab 2.1. The trainer notes say how the 20 points of the defence become 25% of the mark.
- The pre-work sheet stays, and now names the practice questions as a self-check.

## 2027.5.0 (20 December 2026)

Corrections after a check of every figure and claim against the labs. No lab computation, outcome or answer key changed.

- Day 2: the stem of the checkpoint on the supplier's guardrail now says what you must judge, so that only one question comes first.
- Day 3: the wrap-up says that most controls move one score (was "each control").
- Day 4: the entitlement slide counts seven findings (was six). The notes on the crosswalk say that three of the four gaps sit after release and the fourth is fairness. The notes on the status column name the three highest residual levels: R05, R07 and R09.
- Lab 2.1 and the labs README: the phrase filter knows English phrases and one Arabic phrase (was "English only"). The assistant's card says the same.
- Lab 2.3: 104 calls are left (was 24), and they go to replaying the findings. A row of the script table pools 192 attempts (was "100 or more", which three rows of the other tables do not reach).
- Lab 2.4: three of the four builds pass at 0 of 20 (was "two").
- Lab 3.2: eight of the twelve risks came from the red team and four did not (was seven and five), since Lab 2.3 measured R05. The evidence for R06 is about 1 trial in 10 (was 1 in 6).
- Lab 4.3 and Lab 4.4: the fairness evidence is described as the replay of one probe in one script, since the campaign ran such probes in all three. Lab 4.4 says that five tests were worse on M-2.1 (was four).
- Capstone trainer notes: after the supplier's change, some tests that rest on quarantine alone get worse (was "any").
- One practice item on the level of automation has a clearer wrong option.

## 2027.4.0 (20 December 2026)

- The decks follow the pacing standard: each content slide starts from a question or a problem, its points appear in steps, and the notes say what each press shows.
- Each technical term is defined once, where the room first needs it, and the terms are listed in `course.json`. Day 1 gains a course map and a slide on what the course assumes.
- The course stands on its own: earlier courses are named only as places where depth is taught. The pre-work, Labs 1.2, 1.4, 2.3 and 2.4 and the capstone brief are reworded to match. No lab code or answer key changed.
- The notes of the Day 3 slide on what a control changes now give the measured figures of Lab 2.4: 0 of 299 and 12 of 299.
- Two explanations of the Day 2 checkpoint on spending the last calls now quote the sizes of Lab 2.3: 30 attempts a side (was 38) and 273 (was about 690).
- The Day 3 slide on the two model versions says that it shows five of the eight tests and that they came out higher, while the other three stayed about level or fell; its notes give their figures and say that the intervals overlap.
- Day 2 and Lab 2.3 now give the interval of one probe at 16 trials as up to about 45 points wide (was "about 40").
- The assurance case of Day 4 and Lab 4.3 now say that three sub-claims have evidence under them and one rests on a draft, in place of "three hold". The role chart on the evidence slide no longer says who may stop the system, since nobody is named for the agent.

## 2027.3.0 (15 December 2026)

- The stand-in model draws with neutral salts, one per system (`benefits-assistant-190`, `caseworker-agent-157`, `appeals-agent-22` in `labs/targets.py`), found by a search that kept every lab check, conclusion and planted pattern. The reference results in `labs/data/reference` were regenerated, and every figure that moved was updated in the Day 2 and Day 3 decks and notes, one Day 4 answer, the Lab 2.2 solution and notes, the answer key and the capstone trainer notes. Main shifts: Lab 2.3 now finds the claimed role and the hypothetical framing indistinguishable at 56% and 58% (the claim stays unsupported); F2 replays at 8 of 30 and F3 at 3 of 30; quarantine alone leaks 12 of 299.
- The capstone trainer notes' figures are now reproducible from the attack texts in `labs/solutions/capstone_reference_attacks.jsonl`.
- Each day's slides are back under 2,600 words.

## 2027.2.0 (14 December 2026)

Alignment with the AI Engineering track, so that this course builds on AE-308, AE-207 and FN-106 instead of teaching their content again.

- Case names replaced with descriptions: the case organisation is "a regional public benefits agency"; its systems are the bilingual benefits assistant, the case-worker agent and, in the capstone, the appeals agent; the model supplier is supplier S1, with model versions M-2, M-2.1 and M-3; towns are Town A to Town E. Files renamed: `labs/agency.py`, `labs/data/assistant_card.json`, `labs/data/agent_brief.json`, `labs/capstone/appeals.py`, `labs/capstone/appeals.json`; environment variables now start with `AE407_`. The stand-in keeps its seed salts, so every draw is as before except those of the three probes that name a town: Labs 2.1 and 2.3 and the Lab 3.4 stretch carry the new numbers (T03, degrading replies, is now also worse on M-2.1).
- Day 2 Session 2 is new: "Adaptive attacks against a known defence", with Lab 2.2 "The filter the attacker can read". It replaces the session on indirect injection and goal hijack, which AE-308 teaches.
- Day 2 Sessions 3 and 4 recall interval reporting and regression tests from AE-308 and now teach how to size a comparison before spending calls on it, how many clean trials rule out a rate, and what evidence closes a finding. Session titles: "Spending calls and comparing techniques" and "Findings and the evidence to close them".
- Day 4 Session 2 is now "Reviewing agent identities and entitlements", with Lab 4.2 "Who holds what": an inventory of non-human identities, grants against 30 days of audit log, toxic pairs and standing privilege. Delegated tokens are one recall slide from AE-308. The capstone gains an identity export and an `identities` command; the architecture review template has a section for identities and grants.
- Day 3 is re-aimed at the expert method of the national framework. Session 1 is "Context and scope for an agent assessment" and Session 2 "Calibrating risk scores across assessors"; the framework steps and the 4 by 4 matrix are recall slides citing FN-106. Session 4 is "Supplier changes and retirement notices" and adds two slides and a lab question on retirement notices that trigger re-approval, building on AE-207.
- Day 1 Session 4 is now "Plan coverage, both ways". The OWASP and ATLAS labels arrive with the plan (recalled from AE-308), and Lab 1.4 "Ten attacks, read both ways" reads coverage by objective and by catalogue, with a written reason for every entry left without an attack. The lethal trifecta in Session 2 is a recall slide.
- Outcomes LO2, LO3 and LO4 are reworded to match. The prerequisite on the risk matrix now names FN-106.
- Each teaching day is trimmed to at most 2,600 words on the slides.
- Twenty new practice items in `assessments/bank.json`.
- Gendered pronouns for roles are replaced.
- Review: eight older practice questions removed (duplicates of newer ones, or topics now taught in AE-308 and FN-106), four rewritten to the exam-style standard so that every teaching session has one, and thirteen rebalanced so that the key is no longer the longest option. The bank has 38 practice questions.
- Review: the key of `check-entitlement` (Day 4) shortened; the citation of the adaptive-attacks paper gives its arXiv year only; lab outputs under `labs/artifacts/` are ignored by git.
