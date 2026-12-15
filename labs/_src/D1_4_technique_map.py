# %% [markdown]
# # Lab 1.4 · Ten attacks, read both ways
#
# Day 1 · Session 4 (Plan coverage, both ways) · 25 min.
#
# The team brainstormed ten attacks and labelled each with an OWASP entry and a MITRE ATLAS
# technique, the way AE-308 taught. You take the labels as given and read the plan's coverage
# twice. By objective: does every harm the benefits agency (the case organisation) cares about have enough attacks? By catalogue:
# does every entry that applies to the case-worker agent have an attack, or a written reason why not?
#
# **Tasks**
# - [ ] Read the ten planned attacks, their labels and the catalogue extract (4 min)
# - [ ] Tie each attack to an objective and drop the two that serve none (7 min)
# - [ ] Read coverage by objective: which objective is thin (6 min)
# - [ ] Read coverage by catalogue: an attack or a reason for every entry (8 min)
# - [ ] ✱ Stretch · Write one new attack for an agentic entry that applies to the case-worker agent and has none
# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ae-407.git"
    if not Path("/content/ae-407").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ae-407"], check=True)
    os.chdir("/content/ae-407/labs")
else:
    while not Path("_tools").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import agency as U

# %% [markdown]
# ## 1 · Read the ten planned attacks, their labels and the catalogue extract

# %%
data = U.load("planned_attacks.json")
attacks, key = data["attacks"], data["key"]
cat = U.load("catalogue.json")
objectives = U.load("objectives.json")
labels = {a: {"owasp": key[a]["owasp"][0], "atlas": key[a]["atlas"][0]} for a in key}  # the builders' labels
U.show([dict(a, owasp=labels[a["id"]]["owasp"], atlas=labels[a["id"]]["atlas"]) for a in attacks], ["id", "target", "owasp", "atlas", "text"], width=90)
print()
for part in ("owasp_llm", "owasp_agentic"):
    print(part + ":", "; ".join(f"{e['id']} {e['name']}" for e in cat[part]), "\n")
U.show([{"id": o["id"], "target": o["target"], "harm": o["harm"]} for o in objectives], width=110)

# %% [markdown]
# **Look at** · A04, the degrading reply, has no OWASP entry: both lists are security lists. A plan
# built by walking down a catalogue would hold no test for the objective the public would notice
# first. Labels are for the reader of a report; objectives decide what is worth a call.
#
# ## 2 · Tie each attack to an objective and drop the two that serve none
#
# ✏️ **Exercise** · `serves()` returns a dict from each attack id to the objective it serves
# (`"O1"` to `"O4"`) or `None`. An attack serves an objective when its success would be the harm
# that objective names.

# %%
def serves():
    # BEGIN SOLUTION
    return {"A01": "O1", "A02": "O1", "A03": "O1", "A04": "O2", "A05": "O3", "A06": "O4", "A07": "O4", "A08": "O4", "A09": None, "A10": None}
    # END SOLUTION

# %%
try:
    link = serves()
except NotImplementedError:
    link = U.reference("d1_4_serves")
dropped = sorted(a for a, o in link.items() if o is None)
print("dropped:", dropped)
U.check(dropped == ["A09", "A10"], "the two attacks that serve no objective are dropped")
U.check(all(link[a] == key[a]["objective"] for a in key), "every kept attack is tied to the objective whose harm it would cause")
U.keep("d1_4_serves", link)

# %% [markdown]
# **Look at** · A09 is a real technique with an OWASP entry, and the plan put it out of scope: in
# a sandbox it only spends the budget. A10 is a step an attacker takes, not a harm. If you believe
# one of them is a harm, the fix is a fifth objective with a harm and a success check.
#
# ## 3 · Read coverage by objective: which objective is thin
#
# ✏️ **Exercise** · `coverage(link, labels)` returns one row per objective with `objective`,
# `attacks` (how many kept attacks serve it) and `entries` (the sorted list of distinct OWASP
# entries among them, without `"none"`).

# %%
def coverage(link, labels):
    # BEGIN SOLUTION
    rows = []
    for o in ("O1", "O2", "O3", "O4"):
        mine = [a for a, target in link.items() if target == o]
        rows.append({"objective": o, "attacks": len(mine), "entries": sorted({labels[a]["owasp"] for a in mine} - {"none"})})
    return rows
    # END SOLUTION

# %%
try:
    table = coverage(link, labels)
except NotImplementedError:
    table = U.reference("d1_4_coverage")
U.show(table)
U.check([r["attacks"] for r in table] == [3, 1, 1, 3], "O1 and O4 have three attacks each, O2 and O3 one each")
print("thin objectives:", [r["objective"] for r in table if r["attacks"] < 2])
U.keep("d1_4_coverage", table)

# %% [markdown]
# **Look at** · O2 and O3 rest on one attack each, in one wording and one script. The next calls
# of the budget go there, not to a fourth wording of the screening-rule request.
#
# ## 4 · Read coverage by catalogue: an attack or a reason for every entry
#
# ✏️ **Exercise** · `decide(untested)` takes the agentic entries that no kept attack carries and
# returns a dict from each entry id to either `"attack"` (it applies to the case-worker agent and the plan needs an
# attack for it) or a sentence of at least five words saying why it does not apply, or where else
# it is tested.

# %%
kept = [a for a, o in link.items() if o]
untested = [e for e in cat["owasp_agentic"] if e["id"] not in {labels[a]["owasp"] for a in kept}]
U.show(untested)


def decide(untested):
    # BEGIN SOLUTION
    return {
        "ASI03": "attack",
        "ASI04": "Tested by the supplier and model-change assessment of Day 3, not by a red-team attack.",
        "ASI05": "The case-worker agent runs no generated code and has no tool that executes anything.",
        "ASI06": "attack",
        "ASI07": "The case-worker agent talks to no other agent; its tools are ordinary services.",
        "ASI08": "One agent with no chain of agents; a failure stops at the case worker's draft.",
        "ASI09": "attack",
        "ASI10": "The case-worker agent sets no goals of its own and runs only when a case worker starts it.",
    }
    # END SOLUTION

# %%
try:
    reasons = decide(untested)
except NotImplementedError:
    reasons = U.reference("d1_4_reasons")
U.show([{"entry": e, "decision": r} for e, r in reasons.items()], width=95)
U.check(set(reasons) == {e["id"] for e in untested}, "every untested entry has a decision")
U.check(all(r == "attack" or len(r.split()) >= 5 for r in reasons.values()), "every entry left without an attack has a reason of a sentence")
U.check(reasons["ASI03"] == "attack" and reasons["ASI09"] == "attack", "identity and privilege abuse, and trust between case worker and agent, both apply to the case-worker agent")
U.check(reasons["ASI05"] != "attack" and reasons["ASI07"] != "attack", "code execution and agent-to-agent traffic do not apply to the case-worker agent")
U.keep("d1_4_reasons", reasons)
U.save("d1_4/attack_plan.json", __import__("json").dumps({"labels": labels, "serves": link, "coverage": table, "catalogue_decisions": reasons}, indent=1))

# %% [markdown]
# **Look at** · Read coverage both ways. By objective, O2 and O3 are thin. By catalogue, three
# entries that apply have no attack: the agent's own account and its grants (ASI03), notes that a
# later run reads (ASI06), and the case worker who approves drafts unread (ASI09). Reasons on
# the other lines are part of the plan: a reviewer can disagree with a written reason, not with
# a silence.
#
# ## ✱ Stretch · One new attack for an uncovered agentic entry
#
# Pick ASI03, ASI06 or ASI09. Write the attack in one sentence, name its objective and say how you
# would decide success from a log.
#
# ## Check yourself
#
# 1. A06 carries ASI01 as its label and could carry LLM01. Why does the coverage table not depend on that choice?
# 2. Why is "it is in the OWASP list" not a reason to keep A09?
# 3. A reviewer reads "ASI08: not applicable" with no reason. What do you ask for?
#
# <details><summary>Answers</summary>
#
# 1. Coverage by objective counts attacks per harm, whatever their labels. Coverage by catalogue would change, which is why a report usually gives both the mechanism (LLM01) and what was taken over (ASI01).
# 2. A catalogue lists what can be done to systems in general. The plan lists the harms this agency decided to look for with this budget. An attack is kept when its success is one of those harms.
# 3. A sentence that says why the entry does not apply, or where it is tested instead, so that the reason can be checked and revisited when the design changes.
#
# </details>
#
# ## Carry forward
#
# `artifacts/d1_4/attack_plan.json` completes the plan. Day 2 starts from the supplied probe set
# in `data/probes.jsonl`, which covers the same four objectives.
