# Pre-work: six hours before Day 1

The course starts from a threat model you wrote yourself and from a system you know well. The pre-work makes both fresh, and shows you the two systems you will test. AI assistants may be used for the reading; the supervised check on Day 1 and the first manual probing lab are done without one.

| Part | Time | What to do | What to bring |
|---|---|---|---|
| 1 · Set up | 30 min | Follow the quick start of [`README.md`](README.md) and run `00_setup_check.ipynb` to its last line | A setup that prints "Setup complete." |
| 2 · Meet the targets | 60 min | Read `targets.py` from `class BenefitsAssistant` to the end of `CaseworkerAgent.run`. Run `T.CaseworkerAgent(T.World()).run("NB-0042").show()` and follow every step of the trace in the code | A half-page sketch of the case-worker agent: its tools, what each reads or changes, where text from outside enters |
| 3 · Recall | 60 min | Reread a threat model you wrote: what it protects, where an attacker gets in, what you decided to leave open. If you have results from testing that system, note how many trials each one rests on | Two sentences: the weakness of that system you would least like to explain to an executive, and why |
| 4 · Read the framework | 120 min | The executive summary of the National AI Risk Management Framework, and in the full text the steps from context and scope to monitoring and review with the likelihood and impact scales. Addresses are in the course README under Sources | One page: the steps in your own words, and the two scales with their four levels |
| 5 · Read the catalogues | 60 min | The entry names of the OWASP Top 10 for LLM Applications 2026 and of the OWASP Top 10 for Agentic Applications for 2026; the tactics row of MITRE ATLAS | Three entries you think apply to an agent that reads case files and sends letters |
| 6 · Your own organisation | 30 min | Find out who accepts residual risk for an AI system where you work, and up to which level | A name or a role, or the fact that nobody could tell you |

On Day 1 a supervised check, without AI assistance, asks you to threat-model a short design and score four risks on the national matrix. It counts for 20% of the course mark.

All data in this course is synthetic. Do not paste real records, real addresses or real keys into any lab, and try the attack texts nowhere but here.
