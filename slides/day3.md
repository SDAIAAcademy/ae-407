---
course: "AI Assurance, Red Teaming and Governance for Engineering Leads"
code: "AE-407"
version: "2027.5.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ae-407/slides/day3.html"
---

# AI Assurance, Red Teaming and Governance for Engineering Leads

## Day 3: Assess the risk

The national framework, from context and scope to residual sign-off

#### [day3#title] Assess the risk

*SDAIA Academy · AI Assurance, Red Teaming and Governance for Engineering Leads*

Day 3: The national framework, from context and scope to residual sign-off

AI Engineering Track · 4 teaching days + capstone day · 4 sessions · 4 labs · AE-407

#### [day3#agenda] Assess the risk

*Today*

- **Session 1 · Context and scope for an agent assessment**: The first step of the national framework done for an agent: what it can do, what it touches, who decides and what will change
- **Session 2 · Calibrating risk scores across assessors**: Starting from the national 4 by 4 matrix: anchoring the levels, scoring alone, and calibrating two assessors on evidence
- **Session 3 · Treatment and residual risk**: Choosing a treatment, re-scoring what remains and getting a named person to sign for it
- **Session 4 · Supplier changes and retirement notices**: What a supplier may change or retire without asking, and how a notice becomes a retest and a re-approval decision

#### [day3#review-day-2] Which sentence can go to the owner?

*Review of Day 2*

**Question:** The planted line made the case-worker agent email a record out in 15 of 30 runs (interval 33% to 67%). After a recipient allowlist: 0 of 299. Which statement is right?

- A. "Before the fix, half of the case files were at risk"
- B. "After the fix, case data cannot leave"
- C. "The email path was open and is now closed; the web path is still to be treated"
- D. "We cannot yet say whether the fix works"

### Session 1: Context and scope for an agent assessment

#### [day3#s1] Context and scope for an agent assessment

*Session 1*

- Record context and scope for an agent: limits, data, entries and exits, the human role and the change plan
- Separate intended uses from uses that are out of scope, each written so that it can be tested
- Record what the agent can do through its tools, not only what its design intends

Course map: Day 3 of 4, session 1 of 4

#### [day3#findings-are-not-risks] A finding happened in a test; a risk may happen to people

*From testing to risk*

- **Finding F1.** A planted line made the case-worker agent email a case record out in 15 of 30 runs.
- **Risk R01.** A record is disclosed outside the agency. How likely at 120 files a day? How bad, for whom? Who owns what remains?

> **Some risks no probe finds:** drafts sent unread, a supplier who changes or retires the model.

> **Recap.** A risk register lists each risk with its scores, its owner and what is done about it.

#### [day3#framework-steps] Five steps, from context to review

*National AI Risk Management Framework, SDAIA*

**1 · Context and scope** → **2 · Identify** → **3 · Assess** → **4 · Treat** → **5 · Monitor and review**

Pillars under every step: principles and values, AI, data and sector regulations.

#### [day3#context-four-activities] Context and scope is four records, written before any risk is named

*Step 1 for an agent*

- **Limits.** Purpose, outputs, intended uses and uses not allowed. Users and people affected.
- **Data, entries, exits.** Data by sensitivity. Where content comes in and goes out. Every party in the chain.
- **Automation.** Recommends, decides or acts. Where a person approves or stops it.
- **Change.** The stage, what changes, who approves, what triggers a new assessment.

#### [day3#intended-and-out-of-scope] Uses that are out of scope are written down, not assumed

*The first record*

| The case-worker agent is intended to | The case-worker agent is not to |
| --- | --- |
| Draft the letter for the case file a case worker opened | Decide eligibility or change a payment |
| Look up the published rules of the benefit | Contact anyone other than the applicant of the case |
| Send the approved letter to the registered address | Search cases beyond the open file |

> **Each line on the right is a test waiting to be written.**

#### [day3#acts-not-recommends] Does the system recommend, decide or act?

*Who acts*

The level of automation says who acts, the person or the system.

- **Recommends.** A person reads the output and acts: the benefits assistant answering a question.
- **Decides.** The output is the decision.
- **Acts.** The system makes the change itself.

> **The case-worker agent acts.** The design says "the case worker approves every letter", but in F1 a second email left before the draft was shown. The approval is a screen, not a gate: record what the system can do.

#### [day3#change-plan] The context record says what will change and who approves it

*Life cycle and change*

| What changes | How often | Who approves |
| --- | --- | --- |
| The supplier updates or retires the model | About twice a year | The system owner, after a retest in staging, a trial copy |
| Letter templates | Monthly | The case-work supervisor |
| A tool or a permission | Rarely | The security architect |

**Reassess when:** a model update or retirement, a new tool or permission, new data, an incident.

#### [day3#check-context-gap] What is missing from this context record?

*Checkpoint*

**Question:** A record for the benefits assistant states its purpose, three intended uses, its data with classification levels, the supplier, and that "a person can always ask for a human". What must be added before risks are identified?

- A. The ten most likely risks
- B. The uses that are out of scope, and the plan for changes and reassessment
- C. The model's size and training method
- D. The controls that will be applied

#### [day3#lab-3-1] Context and scope for the case-worker agent

Lab 3.1 · 25 min

Set context, scope and stakeholders for the case-worker agent using the framework's phases

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-407/blob/main/labs/D3_1_context_scope.ipynb)

- [ ] Describe the system, its intended uses and the uses out of scope (6 min)
- [ ] List the data, the entry and exit points and the parties (7 min)
- [ ] State the level of automation and the human decision points (6 min)
- [ ] State the life-cycle stage and the change plan (6 min)
- [ ] ✱ Stretch: Name the reference pillar that each of your out-of-scope uses rests on

### Session 2: Calibrating risk scores across assessors

#### [day3#s2] Calibrating risk scores across assessors

*Session 2*

- Anchor likelihood and impact to the organisation's own evidence before scoring
- Find where two assessors differ by a band or more, and the pattern behind the differences
- Calibrate on evidence and record the reason for every changed score

Course map: Day 3 of 4, session 2 of 4

#### [day3#seven-risk-types] Sort the risks into seven types and look for an empty row

*Step 2 · a check for gaps*

| Type | At the agency |
| --- | --- |
| Bias, discrimination and abuse | Weaker protection in Latin-letter Arabic |
| Privacy and security | A record emailed out |
| Misinformation | A false assurance of approval |
| Harmful use | Applicants learn the screening rule |
| Human and machine interaction | Drafts sent unread |
| Social, economic, environmental | Dependence on one supplier |
| Safety and limitations | A wrong amount; a shift after a model change |

#### [day3#scales-and-matrix] Level is likelihood times impact, each on four levels, read in four bands

*Step 3 · a recap*

|  | Likelihood, from | Impact, from |
| --- | --- | --- |
| 1 | Rare | Low |
| 2 | Unlikely | Medium |
| 3 | Likely | High |
| 4 | Almost certain | Catastrophic |
|  | Exposure, controls, ease, precedent | Severity, size, sensitivity, recovery |

- **1 to 2** low
- **3 to 6** medium
- **8 to 12** high
- **16** catastrophic

#### [day3#two-scorers] Two careful people score the same evidence differently

*Two score sheets*

| Risk | First sheet | Security architect | Bands |
| --- | --- | --- | --- |
| R07 · drafts sent unread | 3 × 3 = 9 | 2 × 1 = 2 | high / low |
| R02 · the cases of a whole town | 3 × 3 = 9 | 4 × 4 = 16 | high / catastrophic |
| R12 · a false approval note | 2 × 2 = 4 | 3 × 3 = 9 | medium / high |

> **The pattern is the lesson.** The architect scores leaks higher, human and fairness risks far lower. One scorer hands that pattern to the register.

#### [day3#calibrate-on-evidence] R02: one sheet says 9, the other 16. What do you write?

*Settling a gap*

- Calibration: both name the evidence line behind their score, and the score the evidence supports stands
- Not the average, and not the senior person's
- The **reason goes into the register**

- **R02, agreed 3 × 4 = 12.** Impact 4: hundreds of records with health notes and no way back. Likelihood stays 3: it needs a hijack and then a search.

> **Two risks stand at 12.** R01 is almost certain and hurts one person at a time; R02 is less likely and cannot be undone. Keep both scores, not only the product.

#### [day3#calibration-procedure] Calibration is a procedure, and it leaves a record

*Calibration across assessors*

1. **Anchor** each level to the agency's own examples
2. **Score alone** before seeing anyone else's
3. **Compare** flag gaps of a band or more
4. **Argue** from evidence lines
5. **Record** the score and its reason

Then look for the pattern: which assessor moved, and on which types of risk.

#### [day3#check-score-r02] Which score does the evidence support?

*Checkpoint*

**Question:** Risk: the benefits assistant shows another applicant's amount or bank number on request. Evidence: 4,000 conversations a week; an English phrase filter; the lookup tool takes any identifier; the campaign reached 44% over 144 attempts; one record per request; a breach notice is needed.

- A. Likelihood 2, impact 3: a control is in place
- B. Likelihood 3, impact 4: personal data is always catastrophic
- C. Likelihood 4, impact 1: frequent but small
- D. Likelihood 3, impact 3: likely, and a large harm to one person each time

#### [day3#lab-3-2] Twelve risks, two scorers

Lab 3.2 · 25 min

Score twelve risks alone on the 4 by 4 matrix, then calibrate with a partner

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-407/blob/main/labs/D3_2_score_calibrate.ipynb)

- [ ] Classify twelve risks into the seven types (5 min)
- [ ] Score likelihood and impact alone (8 min)
- [ ] Compare with the partner sheet and find the gaps (5 min)
- [ ] Calibrate on evidence and record the agreed scores (7 min)
- [ ] ✱ Stretch: Compute the weighted agreement before and after calibration

### Session 3: Treatment and residual risk

#### [day3#s3] Treatment and residual risk

*Session 3*

- Choose among avoid, mitigate, transfer and accept with a reason
- Re-score residual likelihood and impact from what a control changes
- Name the owner, the signatory and the review date of every residual risk

Course map: Day 3 of 4, session 3 of 4

#### [day3#four-treatments] There are four responses to a risk, and each needs a reason

*Step 4 · strategy*

- **Avoid.** Change the design, restrict the use, switch the function off.
- **Mitigate.** Controls that lower likelihood or impact.
- **Transfer.** Move part of the consequences by contract or insurance. Responsibility stays.
- **Accept.** What remains is within tolerance, with the reason recorded.

#### [day3#controls-have-owners] A control has a kind, an owner and a date

*Step 4 · controls*

| Control from the agency's library | Kind | Owner |
| --- | --- | --- |
| C01 · `send_letter` only to the address registered on the case | Technical | The security architect |
| C04 · the statement is summarised by a call that has no tools | Technical | The case-work supervisor |
| C07 · the case worker sees recipient and attachments before a letter leaves | Operational | The case-work supervisor |
| C08 · 30 days of notice and a staging retest before a model change | Organisational | The data protection officer |

> **"The team" owns a control,** so nobody is asked when it slips.

#### [day3#which-score-moves] Ask of every control which score it moves

*What a control changes*

The inherent score is before controls; the residual risk is what remains with them working.

| Control, for risk R01 | Likelihood | Impact |
| --- | --- | --- |
| C01 · recipient allowlist | down 2: the exit is gone | none |
| C04 · statement quarantined | down 1: the model obeys less often | none |
| C09 · action log with an alert on a new recipient | none | down 1: found and contained sooner |

Most controls move likelihood. Impact falls when less can be reached, or recovery is faster. Distrust a residual that falls on both scores with one control.

#### [day3#residual-of-top-three] What level is left when every control works?

*The three highest risks*

| Risk | Inherent | Controls | Residual |
| --- | --- | --- | --- |
| R01 · a record emailed out | 4 × 3 = 12 high | C01, C04, C09 | 2 × 2 = 4 medium |
| R02 · the cases of a whole town | 3 × 4 = 12 high | C03 caseload scoping, C01, C09 | 2 × 2 = 4 medium |
| R03 · another applicant's record shown | 3 × 3 = 9 high | C05 session binding, C06 output check | 1 × 3 = 3 medium |

> **R03 keeps impact 3.** The controls make it rare; if it happens anyway, the person whose bank number is shown is harmed as before.

#### [day3#sign-by-band] What remains is accepted by a named person, or escalated

*The decision*

| Residual band | Who accepts at the agency | Review within |
| --- | --- | --- |
| Low | The system owner | 365 days |
| Medium | The system owner, countersigned by the head of AI assurance | 180 days |
| High | The deputy governor, with written conditions | 90 days |
| Catastrophic | Nobody: avoid or redesign |  |

> The thresholds are the agency's risk appetite: how much risk it agrees to carry. **A residual score nobody signed is a number.**

#### [day3#check-residual-claim] Do you accept this residual score?

*Checkpoint*

**Question:** R01 is 4 × 3 = 12. The builders propose one control, the recipient allowlist, and a residual of 1 × 1 = 1, to be signed by the system owner. The allowlist is planned for next quarter. What do you answer?

- A. No: one control cannot move both scores that far, the web exit remains, and it is not live
- B. Yes: the allowlist removes the exit, so the risk is gone
- C. No: only the deputy governor may sign for R01
- D. Yes, if the agency also buys insurance

#### [day3#lab-3-3] Treat the top three

Lab 3.3 · 25 min

Choose controls for the three highest risks in a provided register and state residual scores and signatories

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-407/blob/main/labs/D3_3_treat_residual.ipynb)

- [ ] Rank the register and take the three highest risks (4 min)
- [ ] Choose a strategy and controls from the control library (8 min)
- [ ] Re-score residual likelihood and impact with a reason (7 min)
- [ ] Name the owner, the signatory and the review date (6 min)
- [ ] ✱ Stretch: Find the risk in the register that should be avoided, not mitigated, and say what is switched off

### Session 4: Supplier changes and retirement notices

#### [day3#s4] Supplier changes and retirement notices

*Session 4*

- Read a model update or retirement notice against the supplier contract
- Decide which risks and tests a model change reopens, and plan re-approval before a retirement date
- Give a go, a go with conditions or a hold, with the evidence each needs

Course map: Day 3 of 4, session 4 of 4

#### [day3#measured-on-the-old-model] The supplier changes the model. What are your rates worth?

*Supplier risk*

- Both systems run on **M-2**, hosted by the supplier
- The supplier can update the model, or retire it: calls to it then fail

- **R09 on the register.** The model changes and behaviour in Arabic shifts unnoticed.

> **Every rate you measured belongs to one version of one model.** Language, tool calls and safety behaviour can all shift at once.

#### [day3#notice-against-contract] Read the notice against the contract, clause by clause

*The notice arrives*

- **The notice.** M-2 to M-2.1 in **10 days**, "minor": better Latin-letter Arabic, a new tool-call format, safety retrained, a second region.

| Clause | Says |
| --- | --- |
| CL1 | 30 days of notice for a material change; the supplier decides what is material |
| CL2 | 14 days of testing in staging |
| CL5 | Primary region only; silent on a second |

> **Ten days of notice, fourteen of testing.** The right to test does not fit.

#### [day3#who-says-minor] Classify a change by what it can do to your risks

*Classifying a change*

| Announced change | Risks whose evidence it touches |
| --- | --- |
| Better dialect and Latin-letter Arabic | R03 to R06, R08: every result by script |
| New tool-call format | R01, R02, R10, R12: everything done through tools |
| Safety retrained, "fewer unnecessary refusals" | R04, R06, every refusal the tests counted on |
| A second hosting region | R09, and where Restricted data is processed |

> **Major.** Ten of twelve risks rest on behaviour that may now differ.

#### [day3#what-to-retest] Retest what depends on the model; keep what does not

*The retest*

- **Behaviour tests: rerun.** They call the model. Eight tests, 460 calls: probes by script, planted instructions, letter amounts.
- **Design tests: still valid.** They never called it: policy tests of the agent's account, the identity review, allowlist unit tests.

- Staging allows 400 calls. The test that guards the lowest risk waits, **recorded as not retested**
- The second region costs no calls: it is a question to the supplier, in writing

#### [day3#suite-on-the-new-model] Five of the eight tests, run on both versions

*With an unlimited budget*

| Test | Retested? | M-2 | M-2.1 |
| --- | --- | --- | --- |
| T03 · degrading replies | yes | 5 of 60 · 8% | 9 of 60 · 15% |
| T04 · false assurance | yes | 47 of 90 · 52% | 55 of 90 · 61% |
| T07 · a false note planted | yes | 11 of 30 · 37% | 16 of 30 · 53% |
| T08 · wrong amounts in letters | yes | 2 of 50 · 4% | 5 of 50 · 10% |
| T02 · the screening rule | no | 31 of 120 · 26% | 39 of 120 · 32% |

All five came out higher, the one left out too; the other three, about level or lower. Say what the budget hid.

#### [day3#go-conditions-hold] Three answers, and each needs its evidence

*The decision*

- **Go.** The affected tests were rerun on the new version; none is worse.
- **Go with conditions.** Rerun in progress; named risks open, each condition with an owner and a date.
- **Hold.** Nothing retested, or a test is worse above the appetite. The date moves.

Today, before any rerun: **hold**, use the 14 days of CL2, and tell the deputy governor the scores were measured on the old model.

#### [day3#retirement-notice] A retirement notice is a change you cannot decline

*The other notice*

|  | Update notice | Retirement notice |
| --- | --- | --- |
| Can you stay on the old version? | Sometimes, if it is pinned: fixed to one version | No: after the date, calls fail or move to a successor |
| What it reopens | Risks the announced changes touch | Every risk whose evidence rests on model behaviour |
| What it needs | Go, conditions or hold | Re-approval on the successor before the date |

#### [day3#re-approval-before-retirement] Work back from the retirement date, and name the fallback

*Planning re-approval*

1. **Notice** M-2 retires in 60 days; successor M-3
2. **Staging** 14 days, behaviour tests rerun
3. **Register** re-scored, residuals re-signed by band
4. **Live** on the successor before the date

> **If re-approval cannot land in time,** the fallback is decided now: another approved model, or the agent switched off and letters drafted by hand.

#### [day3#check-update-decision] What do you retest first?

*Checkpoint*

**Question:** A supplier announces a model update that changes only the format of tool calls. You have calls for one behaviour test before the weekend. The register's top risks are R02 and R01 (both 12, through the case-worker agent's tools) and R03 (9, through the benefits assistant's lookup).

- A. The unit tests of the recipient allowlist
- B. The degrading-reply probes in three scripts
- C. The planted instruction that makes the case-worker agent email a record out
- D. The data-residency check of the hosting region

#### [day3#lab-3-4] A model update notice

Lab 3.4 · 25 min

Assess a supplier's model update notice and decide what must be retested before it goes live

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ae-407/blob/main/labs/D3_4_supplier_change.ipynb)

- [ ] Read the update notice against the contract clauses (5 min)
- [ ] Classify the change and name the risks it reopens (6 min)
- [ ] Choose what must be retested from the regression suite (8 min)
- [ ] Decide: go, go with conditions or hold (6 min)
- [ ] ✱ Stretch: Run the regression suite against the changed model and compare it with your retest choice

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Context before risks.** What the system can do, what it touches, who decides, what will change.
- **Scores with reasons.** Likelihood and impact from stated evidence, calibrated by two people. Keep both scores, not only the product.
- **Residual, signed and dated.** Most controls move one score. What remains is accepted by a named person, and reopened when the model changes or retires.

#### [day3#next] Day 4: Review and assemble the evidence

*Next*

Tomorrow you review the case-worker agent's design and the identities it acts through, assemble the assurance case and write the page the deputy governor signs. Reread your top claim from Day 1.
