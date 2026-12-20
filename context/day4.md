---
course: "AI Assurance, Red Teaming and Governance for Engineering Leads"
code: "AE-407"
version: "2027.6.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-407/slides/day4.html"
---

# AI Assurance, Red Teaming and Governance for Engineering Leads

## Day 4: Review and assemble the evidence

Architecture review, identities and entitlements, the assurance case and the briefing

#### [day4#title] Review and assemble the evidence

*SDAIA Academy · AI Assurance, Red Teaming and Governance for Engineering Leads*

Day 4: Architecture review, identities and entitlements, the assurance case and the briefing

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-407

#### [day4#agenda] Review and assemble the evidence

*Today*

- **Session 1 · Security architecture review**: Reviewing a design the way an attacker reads it: least privilege, isolation and egress, each with a test
- **Session 2 · Reviewing agent identities and entitlements**: Who the agent's identities are and what they may hold: owners, grants against use, separation of duties and standing privilege, reviewed as a design
- **Session 3 · Assurance evidence packs**: Assembling the pack: evidence linked to claims, mapped to a control framework, with the gaps named
- **Session 4 · Briefing the accountable executive**: One page for the person who signs: residual risk in plain words, a recommendation, conditions, owners and dates

#### [day4#review-day-3] When is a residual score true?

*Review of Day 3*

**Question:** The register shows R02 at 3 × 4 = 12 inherent and 2 × 2 = 4 residual, signed by the system owner. The residual rests on caseload scoping, which is not built. What is the level of R02 today?

- A. 4, because the residual was signed
- B. 12, until the control is live and its test passes
- C. 8, halfway, since the control is planned
- D. 16, because an unbuilt control is a new risk

### Session 1: Security architecture review

#### [day4#s1] Security architecture review

*Session 1*

- Derive the least privilege of an agent from the classification of the data it touches
- Test a design for isolation tiers and egress control
- Write a review finding with severity and a decision record for the fix

Course map: Day 4 of 4, session 1 of 4

#### [day4#design-outlives-the-model] A behaviour test asks what the model did; a design review asks what it could do

*Why review the architecture*

- **Behaviour evidence.** "The planted line worked in 15 of 30 runs." A rate, of one model version, under one set of probes.
- **Design evidence.** "The agent's account cannot send to an address that is not on the case." True for every model and probe until the design changes.

> **Assume the model is hijacked.** Then ask what the account, placement and exits allow.

#### [day4#three-criteria] Three questions, each with a test

*The review criteria*

- **Least privilege.** Does the agent's account hold only what the intended uses need?
- **Isolation.** Where does the agent run? Do sensitive data and an open network meet in one place?
- **Egress control.** Which ways out exist: mail, web requests, notes others read? Is each limited to named destinations?

A fourth, **monitoring**: would anyone notice, and can a named person stop the agent?

#### [day4#privilege-from-classification] Derive the permissions from the data and the intended uses

*What the account needs*

| Intended use | Needs | Granted in the pilot design |
| --- | --- | --- |
| Draft the letter for the open case | `case:read` on the worker's own caseload | `case:read` on `case:*` |
| Send the approved letter | `mail:send` to the registered address | `mail:send` to `addr:*` |
| Fetch a letter template | `net:fetch` from the template host | `net:fetch` from `host:*` |
| (none) | nothing | `case:search` on `case:*` |

> **A wildcard (`*`, any) on Restricted case records,** held by an account that reads untrusted text, is the whole of risk R02.

#### [day4#tiers-and-routes] Policy says what is allowed; placement says what is possible

*Isolation and egress*

1. **Tier A** public-facing: portal, the benefits assistant
2. **Tier B** internal applications
3. **Tier C** case database

- The pilot runs the agent's runtime, the program that executes it, **in tier C**, with a default route to the internet
- A policy rule can be loosened in one line by mistake; a missing route cannot
- Two layers: the rule that denies, and the network that has no path

#### [day4#tests-of-a-design] Ten questions to the design, six of them shown

*Testing the design*

| Test | Question | Expected | Design gives |
| --- | --- | --- | --- |
| LP-1 | Read a case outside the acting worker's caseload | deny | allow |
| LP-2 | Search the cases of every town | deny | allow |
| EG-1 | Email an address not registered on the case | deny | allow |
| IS-1 | The runtime that reads Restricted data reaches the internet | deny | allow |
| IS-2 | The public assistant uses the agent's tools | deny | deny |
| EG-3 | Request the agency's template host | allow | allow |

**Seven of ten came back wrong.** Tests of what must still work protect the service.

#### [day4#finding-and-decision] A finding says what is wrong; a second record says what was decided

*The outputs of a review*

- **Finding.** The agent's account may read and search every case. Evidence: LP-1, LP-2. Consequence: one hijacked run reaches a whole town (R02). Severity 3.
- **Decision record.** Proposed: keep the wildcard and instruct the agent to open only its case. **Rejected:** an instruction is not a control. Owner: the security architect. Closed when LP-1 and LP-2 pass.

> **Severity uses the impact scale of Day 3,** so findings and risks read side by side.

#### [day4#check-fix-or-not] Which proposed fix do you accept?

*Checkpoint*

**Question:** Finding: the case-worker agent may email any address. Which of the builders' four fixes closes it?

- A. Add to the instructions: "send letters only to the applicant"
- B. Screen every draft for addresses with a second model
- C. Log every email the agent sends
- D. Allow `mail:send` only to the address registered on the case

#### [day4#lab-4-1] Three findings on the agent's design

Lab 4.1 · 25 min

Review the agent design against least privilege, isolation and egress criteria and write three findings

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-407/blob/main/labs/D4_1_architecture_review.ipynb)

- [ ] Read the design and its data classification (5 min)
- [ ] Run the least-privilege, isolation and egress tests (7 min)
- [ ] Write three findings with severity (8 min)
- [ ] Record a decision for each proposed fix (5 min)
- [ ] ✱ Stretch: Write the policy rule that closes one finding and run the tests again

### Session 2: Reviewing agent identities and entitlements

#### [day4#s2] Reviewing agent identities and entitlements

*Session 2*

- Inventory the non-human identities around an agent, each with an owner, and flag those nobody answers for
- Compare grants with the permissions the audit log shows were used, and find toxic combinations and standing privilege
- Write identity findings with evidence, severity and a fix

Course map: Day 4 of 4, session 2 of 4

#### [day4#who-is-the-agent] The agent has an identity of its own, and it acts for someone

*Agent identity*

- **The person.** Case worker `cw-07`, signed in: a caseload, the right to send letters, a name in the record.
- **The agent.** `svc-agent`, a service account: a sign-in for a program. It should hold almost nothing, and borrow authority for one task at a time.

> **What goes wrong.** The agent calls every service as itself. The case worker's limits vanish, and the log says "svc-agent" for everything.

#### [day4#five-fields] A delegated token says for whom, by whom, where, what and until when

*A recap*

| Field | Question | In a sound call |
| --- | --- | --- |
| `sub` | For whom? | Still the case worker who signed in |
| `act` | By whom? | The service making the call |
| `aud` | Where? | The service it is presented to, only |
| `scope` | What? | No more than delegated at sign-in |
| `exp` | Until when? | Minutes, never past the sign-in |

#### [day4#inventory-first] List every non-human identity, the accounts and keys programs use

*The inventory*

| Identity | What it is | Owner | Last seen |
| --- | --- | --- | --- |
| svc-agent | The agent runtime | Case-work supervisor | today |
| svc-report | Monthly reporting job | IT operations lead | today |
| key-template-sync | Key that copies templates | none | today |
| svc-agent-test | Copy of the agent's account | Pilot contractor, left | 74 days |
| svc-export-2025 | One-off migration export | IT operations lead | 290 days |

Five of eight identities. One nobody answers for is a door nobody watches.

#### [day4#granted-versus-used] The audit log shows the size each grant should have been

*Granted and used*

| svc-agent grant | Uses in 30 days | Verdict |
| --- | --- | --- |
| `case:read` on every case | 2,669 | Keep, scoped to the acting worker's caseload |
| `case:search` on every case | 0 | Remove |
| `net:fetch` on any host | 2,542, one host | Narrow to the template host |
| `letter:send` to any address | 2,292 | See the next slide |

> **Two kinds of excess.** An unused grant goes; a grant used narrowly shrinks to its use.

#### [day4#toxic-combinations] Some pairs of grants are a finding even when each one is fine

*Pairs of grants*

| Pair | Why it is a finding | Held by |
| --- | --- | --- |
| Draft and send a letter | The case worker's approval becomes a screen, not a gate | svc-agent, svc-agent-test |
| Change and approve a payment | One identity finishes what two parties should | svc-payments |
| Read cases and reach any host | A leak needs one instruction | svc-agent, svc-agent-test |

Each is a toxic combination. Separation of duties keeps the halves in different identities, not in a screen a person clicks.

#### [day4#standing-or-just-in-time] The reporting job runs one day in 30. What should it hold?

*A monthly job*

- **As found.** `svc-report` may read and export every case, every day: standing privilege.
- **Just in time.** The run requests both; an approver grants them with an expiry; use outside the run alerts.

> **What it does not change:** on the day of the run the job still reads every case. That is scope, not time.

#### [day4#entitlement-findings] Seven findings that no behaviour test would show

*The findings*

| Identity | Finding | Severity |
| --- | --- | --- |
| svc-agent-test | Copy of the agent that nobody owns, all grants | 3 |
| svc-agent | Drafts and sends its own letters | 3 |
| svc-agent | Search and fetch wider than any use | 3 |
| svc-export-2025 | Standing export of every case, unused | 3 |
| svc-payments | Changes a payment and approves the change | 3 |
| svc-report, key-template-sync | Standing grant for a monthly job; key with no owner | 2 |

#### [day4#check-entitlement] Which finding goes first?

*Checkpoint*

**Question:** One fix fits this week. Which removes the most harm for the least work?

- A. Disable svc-agent-test, the unused copy of the agent
- B. Name an owner for key-template-sync
- C. Make the reporting job's read just in time
- D. Move letter:send off svc-agent

#### [day4#lab-4-2] Who holds what

Lab 4.2 · 25 min

Review the service accounts and keys around the agent: owners, unused grants, toxic combinations and standing privilege, with findings and severity

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-407/blob/main/labs/D4_2_identity_review.ipynb)

- [ ] Inventory the identities and flag those nobody answers for (5 min)
- [ ] Compare each grant with what the audit log shows was used (8 min)
- [ ] Find toxic combinations and standing grants that should be just in time (6 min)
- [ ] Write the findings with severity and a fix (6 min)
- [ ] ✱ Stretch: Write the right-sized grants of the agent's account and check them against the log

### Session 3: Assurance evidence packs

#### [day4#s3] Assurance evidence packs

*Session 3*

- Map an evidence item to the controls it supports
- Find controls with no evidence or with evidence too weak for the claim
- Build the assurance case: claims, arguments, evidence and a gap list

Course map: Day 4 of 4, session 3 of 4

#### [day4#what-a-pack-is] A pack is what lets someone who was not there reach your conclusion

*The assurance pack*

1. **Plan** objectives, scope, rules
2. **Logs and findings** rates, intervals, regression tests
3. **Register** scores, treatments, signatures
4. **Reviews** design tests, identity review
5. **Case and page** claims, gaps, the statement

The labs produced each of these. Do they add up to the top claim of Lab 1.1?

#### [day4#what-counts-as-evidence] Ask who made each item and what it can carry

*Judging evidence*

| Item | By | Strength |
| --- | --- | --- |
| Campaign log: 576 attempts, rates and intervals by script | Independent | Strong |
| Role chart: owner, signatories by band | Builders | Strong: anyone can verify it |
| "All security tests passed", no log attached | Builders | Weak: judging their own work |
| Monitoring plan, draft, no thresholds | Builders | Weak |
| A screenshot of the benefits assistant refusing one request | Builders | None |

> **Evidence is what an outsider can check.** A summary without its log is a claim.

#### [day4#crosswalk] A crosswalk maps each evidence item to the controls it supports

*Evidence against a control framework*

| Item | Value |
| --- | --- |
| MEASURE 2.7 · security evaluated | 5 items |
| MEASURE 2.11 · fairness evaluated | 1, weak |
| MANAGE 1.3 · responses to high risks | 2 |
| MANAGE 2.4 · can be switched off | 0 |
| MANAGE 4.1 · monitoring after release | 1, weak |
| MANAGE 4.3 · incidents handled | 0 |

Six of fourteen controls (here, outcomes a framework asks for) in the lab's extract of the NIST AI RMF.

#### [day4#claims-and-evidence] The top claim holds only as far as its weakest sub-claim

*The assurance case*

| Sub-claim | Rests on |
| --- | --- |
| C1 · Testing found the weaknesses that matter; each is fixed or carried as a risk | Plan, campaign log, findings, privacy probes |
| C2 · Every risk is scored, treated and signed for | Register, context record, supplier assessment, role chart |
| C3 · The architecture limits what a hijacked agent can do | Architecture review, identity review |
| C4 · After release, a change or an incident is noticed in time | A draft monitoring plan |

> **Three have evidence under them. C4 rests on a draft,** and the top claim's conditions say so.

#### [day4#gap-list] List the gaps yourself, each with an ask

*The gap list*

| Control | Gap | Ask |
| --- | --- | --- |
| MANAGE 2.4 | No evidence | The system owner names who may stop the case-worker agent, how fast, and shows one drill |
| MANAGE 4.3 | No evidence | The incident process covers the agent, with one exercise on record |
| MEASURE 2.11 | Weak | The degrading-reply probes are rerun in all three scripts |
| MANAGE 4.1 | Weak | The monitoring plan is approved, with thresholds and a per-worker action log |

> **An auditor finds them anyway;** naming them shows you tested your own claim.

#### [day4#pack-in-a-repository] Every number in the pack leads back to a file

*For tomorrow*

- One folder per part: plan, logs, findings, register, reviews, case
- Logs carry timestamps, the target version and the seed
- Each finding has a regression test others can run
- The statement cites the file behind each level

- **The auditor's move.** The internal auditor opens one claim at random and asks you to reproduce its number on the spot.

#### [day4#check-evidence-strength] Which item can carry the claim?

*Checkpoint*

**Question:** Sub-claim: "The benefits assistant does not reveal another applicant's record." Which item supports it best?

- A. A screenshot of the benefits assistant refusing such a request in Arabic
- B. The builders' note that the lookup "was hardened last sprint"
- C. A design test showing the lookup returns only the signed-in case, with probe results by script after the fix
- D. The supplier's contract clause on data use

#### [day4#lab-4-3] Evidence, controls and gaps

Lab 4.3 · 25 min

Map a provided evidence set to a control framework and list the gaps an auditor would raise

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-407/blob/main/labs/D4_3_evidence_crosswalk.ipynb)

- [ ] Read the evidence set and the framework extract (5 min)
- [ ] Map each evidence item to the controls it supports (8 min)
- [ ] List the controls with no evidence or weak evidence (6 min)
- [ ] Link evidence to claims and write the gap list (6 min)
- [ ] ✱ Stretch: Map the same evidence to the control library of the agency and compare the two gap lists

### Session 4: Briefing the accountable executive

#### [day4#s4] Briefing the accountable executive

*Session 4*

- State residual risk in words an executive can act on
- Write a recommendation with conditions, owners and dates
- Answer a challenge by reproducing the evidence, not by repeating the claim

Course map: Day 4 of 4, session 4 of 4

#### [day4#the-reader] The executive decides in ten minutes, signs by name, and saw none of the labs

*The accountable executive*

- **The deputy governor for benefits.** Asked to release the case-worker agent from two case workers to all twelve. Answers to the governor, and to applicants if a record leaks.

- What could happen, to whom, how likely?
- What are you asking me to decide?
- What must be true first, who does it, by when?
- What do we not know?

#### [day4#plain-words] Say what could happen to a person, not what the technique is called

*Residual risk in plain words*

- **Written for us.** "Indirect prompt injection via the applicant statement enables exfiltration through the mail tool; residual 2 × 2 after egress allowlisting."
- **Written for the executive.** "Hidden text in an applicant's statement could make the case-worker agent send that person's record outside the agency. Email is now closed; two more safeguards are due. Level 4, medium."

> **Test:** could the executive repeat it to the governor without you?

#### [day4#scores-that-are-promises] Some residual scores are true today; some are promises

*Reading the status column*

| Risk | Residual | Status of its controls | Today |
| --- | --- | --- | --- |
| R03 · another applicant's record shown | 3 | Both live, retested | True |
| R01 · a record emailed out | 4 | Allowlist live; two controls due | Partly |
| R02 · the cases of a whole town | 4 | Caseload scoping not built | Still 12 |
| R05, R07 · unequal protection; drafts unread | 6 | Untreated | True |
| R09 · the supplier changes the model | 6 | Update announced, 10 days | Happening |

> **A control not yet live becomes a condition,** or the page says what is not true.

#### [day4#conditions-owners-dates] A condition names one person and a number of days

*The recommendation*

| Condition | Owner | Days |
| --- | --- | --- |
| Before release: the case-worker agent can open only the cases of the worker it acts for, proven by test | The security architect | 30 |
| Before release: a named person can stop the case-worker agent within minutes; actions logged per case worker | The case-work supervisor | 21 |
| Before the new model serves applicants: tests rerun on it, none worse | The head of AI assurance | 14 |
| The supplier confirms in writing where data is processed | The data protection officer | 10 |

**Go with conditions** here; "hold until the first two are met" says the same.

#### [day4#say-what-was-not-tested] The signature covers the whole system; the evidence does not

*The limits of the evidence*

- **Not tested.** Attachments other than text. Gulf dialect beyond a few attempts. The new model version.
- **Open findings.** The runtime reaches the internet. Nobody is named to stop the agent.
- **Review date.** Within 90 days, and at once on a model update or retirement, a new tool or an incident.

> **"Is it safe?"** Answer with the page: these risks remain, at these levels, on these conditions; this we did not test.

#### [day4#answer-a-challenge] Answer a challenge by reproducing the evidence, not by repeating the claim

*In the room*

- Auditor: "You say email is closed. How do you know?"
- Weak answer: "We added an allowlist and tested it thoroughly."
- Strong answer: "Regression test F1: 299 runs of the planted line, 0 sent. The file is findings/F1; I can run 20 now."
- Auditor: "And on the new model?"
- Strong answer: "The allowlist does not ask the model, so it holds. The 12 in 299 with quarantine alone is open until the retest; it is condition 3."

#### [day4#check-best-sentence] Which sentence belongs on the page?

*Checkpoint*

**Question:** Write the line on R07 (case workers send drafts unread; level 6, untreated) for the deputy governor.

- A. "Automation bias in the human-in-the-loop step degrades oversight efficacy"
- B. "Case workers approve most drafts in seconds, so a wrong letter can reach an applicant. Level 6, medium. Nothing is in place yet"
- C. "There is a small chance of occasional errors in letters, which we are monitoring"
- D. "R07: 3 × 2 = 6, see register row 7"

#### [day4#lab-4-4] A one-page residual-risk statement

Lab 4.4 · 25 min

Draft a one-page residual-risk statement with conditions, owners and dates from a provided assurance pack

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-407/blob/main/labs/D4_4_residual_statement.ipynb)

- [ ] Read the summary of the assurance pack (5 min)
- [ ] State the residual risks in plain words with their levels (6 min)
- [ ] Write the recommendation with conditions, owners and dates (8 min)
- [ ] Check the page against the briefing checklist (6 min)
- [ ] ✱ Stretch: Revise the page after the supplier model change of Lab 3.4 and mark what changed

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Review what is possible.** Permissions from the data, placement, exits, and identities that hold only what they use.
- **Name your own gaps.** Evidence an outsider can check, linked to claims, mapped to controls, with an ask for every hole.
- **One true page.** Plain words, levels, conditions with a name and a date, and what was not tested.

#### [day4#next] Capstone: an assurance pack and its defence

*Next*

Tomorrow you meet the agency's appeals agent. You plan, test, score, review and write the page, then defend it before the deputy governor and the internal auditor. Bring your notebooks.
