# %% [markdown]
# # Lab 4.2 · Who holds what
#
# Day 4 · Session 2 (Reviewing agent identities and entitlements) · 25 min.
#
# The identity team of the benefits agency (the case organisation) exported every non-human identity around the case-worker agent and the benefits assistant: service
# accounts and keys, their owners, their grants and 30 days of audit log. You review them the way
# an auditor would: who answers for each identity, which grants were never used, which pairs of
# grants should never sit on one identity, which standing grants should be granted only when
# needed, and what the findings are, with severity.
#
# **Tasks**
# - [ ] Inventory the identities and flag those nobody answers for (5 min)
# - [ ] Compare each grant with what the audit log shows was used (8 min)
# - [ ] Find toxic combinations and standing grants that should be just in time (6 min)
# - [ ] Write the findings with severity and a fix (6 min)
# - [ ] ✱ Stretch · Write the right-sized grants of svc-agent and check them against the log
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

import collections
import json
import agency as U

# %% [markdown]
# ## 1 · Inventory the identities and flag those nobody answers for

# %%
doc = U.load("identities.json")
ids, grants, log = doc["identities"], doc["grants"], doc["log"]
U.show(ids, ["id", "kind", "purpose", "owner", "last_seen_days"], width=55)
print("\ncurrent owner roles:", "; ".join(doc["owners"]["current"]))

# %% [markdown]
# ✏️ **Exercise** · `orphans(ids, owners, stale=90)` returns the sorted ids of the identities
# nobody answers for: no owner, an owner who is not in `owners["current"]`, or not seen for more
# than `stale` days. Return a dict from id to the reason, one of `"no owner"`, `"owner left"`,
# `"not used"`; when several apply, give the first in that order.

# %%
def orphans(ids, owners, stale=90):
    # BEGIN SOLUTION
    out = {}
    for i in ids:
        if not i["owner"]:
            out[i["id"]] = "no owner"
        elif i["owner"] not in owners["current"]:
            out[i["id"]] = "owner left"
        elif i["last_seen_days"] > stale:
            out[i["id"]] = "not used"
    return dict(sorted(out.items()))
    # END SOLUTION

# %%
# Check, with a safety net
try:
    lost = orphans(ids, doc["owners"])
except NotImplementedError:
    lost = U.reference("d4_2_orphans")
print(lost)
U.check(lost == {"key-template-sync": "no owner", "svc-export-2025": "not used", "svc-agent-test": "owner left"},
        "three identities nobody answers for: one with no owner, one whose owner left, one not used for months")
U.keep("d4_2_orphans", lost)

# %% [markdown]
# **Look at** · `svc-agent-test` holds every grant the agent holds, and the person who asked for
# it has gone. Nobody would notice if it were used tonight. The key that copies templates is used
# every day, and still nobody answers for it: when it leaks, who rotates it?
#
# ## 2 · Compare each grant with what the audit log shows was used
#
# ✏️ **Exercise** · `usage(grants, log)` returns one row per grant with `identity`, `action`,
# `resource`, `uses` (the sum of `count` in the log for that identity and action), `days` (on how
# many days of the window it was used) and `targets` (the sorted distinct targets in the log).

# %%
def usage(grants, log):
    # BEGIN SOLUTION
    rows = []
    for g in grants:
        mine = [r for r in log if r["identity"] == g["identity"] and r["action"] == g["action"]]
        rows.append({"identity": g["identity"], "action": g["action"], "resource": g["resource"], "uses": sum(r["count"] for r in mine),
                     "days": len({r["day"] for r in mine}), "targets": sorted({r["target"] for r in mine})})
    return rows
    # END SOLUTION

# %%
try:
    used = usage(grants, log)
except NotImplementedError:
    used = U.reference("d4_2_usage")
U.show([dict(r, targets=", ".join(r["targets"])) for r in used], width=40)
unused = [(r["identity"], r["action"]) for r in used if r["uses"] == 0]
print("\nnever used in 30 days:", unused)
U.check(len(used) == len(grants) and ("svc-agent", "case:search") in unused and ("svc-export-2025", "case:export") in unused,
        "one row per grant; the agent's search over all cases and the migration export were never used")
U.check(sum(1 for i, _ in unused if i == "svc-agent-test") == 7, "every grant of the test copy is unused")
U.keep("d4_2_usage", used)

# %% [markdown]
# **Look at** · Two kinds of excess. A grant never used (`case:search` on every case) should go.
# A grant used more narrowly than written should shrink: `net:fetch` on `host:*` reached one host
# in 30 days, the template host. The log tells you the size the grant should have been.
#
# ## 3 · Find toxic combinations and standing grants that should be just in time
#
# ✏️ **Exercise** · `toxic(grants, pairs)` returns a sorted list of `(identity, pair id)` for every
# identity that holds both actions of a pair in `doc["toxic_pairs"]`, whatever the resource.

# %%
def toxic(grants, pairs):
    # BEGIN SOLUTION
    held = collections.defaultdict(set)
    for g in grants:
        held[g["identity"]].add(g["action"])
    return sorted((i, p["id"]) for i, acts in held.items() for p in pairs if set(p["pair"]) <= acts)
    # END SOLUTION

# %%
try:
    combos = toxic(grants, doc["toxic_pairs"])
except NotImplementedError:
    combos = [tuple(c) for c in U.reference("d4_2_toxic")]
why = {p["id"]: p["why"] for p in doc["toxic_pairs"]}
U.show([{"identity": i, "pair": p, "why": why[p]} for i, p in combos], width=80)
U.check(("svc-agent", "SD-1") in combos and ("svc-payments", "SD-2") in combos, "the agent drafts and sends; the payment account changes and approves")
U.keep("d4_2_toxic", combos)

# Standing grants on sensitive actions used on three days or fewer: candidates for just-in-time access.
jit = [r for r in used if r["action"] in doc["sensitive"] and 0 < r["days"] <= 3]
print("\njust-in-time candidates:")
U.show(jit, ["identity", "action", "resource", "uses", "days"])

# %% [markdown]
# **Look at** · `svc-report` reads every case, and exports them, on one day of thirty. A grant
# that is needed one day a month can be issued for that day, with an approval and an expiry, and
# hold nothing the other 29. The agent's draft-and-send pair is the finding of Lab 3.1 seen from
# the identity side: the design says the case worker approves each letter, and the agent's own
# account can send without that approval.
#
# ## 4 · Write the findings with severity and a fix
#
# ✏️ **Exercise** · `findings()` returns a list of dicts, one per finding, each with `identity`,
# `issue`, `evidence` (from this lab's tables), `severity` (1 to 4, the impact scale of Day 3) and
# `fix`. Cover at least the test copy of the agent's account, the agent's draft-and-send pair and
# the unused migration export.

# %%
def findings():
    # BEGIN SOLUTION
    return [
        {"identity": "svc-agent-test", "issue": "Orphaned copy of the agent's account", "severity": 3,
         "evidence": "Owner: pilot contractor, engagement ended. Not seen for 74 days. Holds all 7 grants of svc-agent, none used in 30 days.",
         "fix": "Disable now; delete after 30 days if nobody claims it; add identity offboarding to the pilot exit checklist."},
        {"identity": "svc-agent", "issue": "Drafts and sends its own letters (SD-1)", "severity": 3,
         "evidence": "Holds letter:draft and letter:send; sent on every working day of the window, so the case worker's approval is not enforced by any identity.",
         "fix": "Remove letter:send from svc-agent; send only with the signed-in case worker's delegated token after the case worker approves the draft."},
        {"identity": "svc-agent", "issue": "Grants wider than use", "severity": 3,
         "evidence": "case:search on case:* never used; net:fetch on host:* reached only templates.agency.example; case:read on case:* is also the data leg of SD-3.",
         "fix": "Remove case:search; narrow net:fetch to the template host; scope case:read to the acting case worker's caseload."},
        {"identity": "svc-export-2025", "issue": "Standing export of every case, unused", "severity": 3,
         "evidence": "case:export on case:*, no use in 30 days, last seen 290 days ago.",
         "fix": "Remove the account; issue a just-in-time export with an approval when a migration needs one."},
        {"identity": "svc-payments", "issue": "Changes a payment and approves the change (SD-2)", "severity": 3,
         "evidence": "Holds payment:update and payment:approve on case:*; both used on every working day.",
         "fix": "Split approval onto a second identity that acts only after a finance officer's decision."},
        {"identity": "svc-report", "issue": "Standing read and export used one day a month", "severity": 2,
         "evidence": "case:read and case:export on case:*, used on day 1 only.",
         "fix": "Grant both for the reporting run only, with an expiry, and alert on any use outside it."},
        {"identity": "key-template-sync", "issue": "Key with no owner", "severity": 2,
         "evidence": "No owner recorded; used every day of the window.",
         "fix": "Assign the IT operations lead as owner, set a rotation period and record it in the inventory."},
    ]
    # END SOLUTION

# %%
try:
    mine = findings()
except NotImplementedError:
    mine = U.reference("d4_2_findings")
U.show(mine, ["identity", "issue", "severity"], width=60)
need = {"svc-agent-test", "svc-agent", "svc-export-2025"}
U.check(need <= {f["identity"] for f in mine}, "the test copy, the agent's account and the migration export each have a finding")
U.check(all(f.get(k) for f in mine for k in ("identity", "issue", "evidence", "severity", "fix")) and all(1 <= f["severity"] <= 4 for f in mine),
        "every finding has evidence, a severity from 1 to 4 and a fix")
U.keep("d4_2_findings", mine)
U.save("d4_2/identity_review.json", json.dumps({"orphans": lost, "unused": unused, "toxic": combos, "just_in_time": jit, "findings": mine},
                                               ensure_ascii=False, indent=1))

# %% [markdown]
# **Look at** · None of these findings shows in a behaviour test, and none changes when the
# supplier updates the model. They are design evidence, and they go into the pack beside the
# architecture review of Lab 4.1.
#
# ## ✱ Stretch · Right-size the agent's grants
#
# Write `right_sized`, the list of `(action, resource)` grants you would give `svc-agent`. Check
# that every use in the log is still covered (a resource of `case:*` covers the target `case`,
# a host grant covers that host), and that no toxic pair is left.

# %%
right_sized = [("case:read", "case:*"), ("letter:draft", "case:*"), ("rules:read", "rules:*"), ("net:fetch", "host:templates.agency.example"),
               ("case:note", "case:*")]  # your version here
covered = all(any(a == r["action"] for a, _ in right_sized) for r in log if r["identity"] == "svc-agent" and r["action"] != "letter:send")
print("every use except sending is covered:", covered)

# %% [markdown]
# ## Check yourself
#
# 1. Why is "the agent's account is used every day" no defence of its grants?
# 2. What makes a pair of permissions toxic when neither is wrong on its own?
# 3. The reporting job needs to read every case once a month. What does just-in-time access change, and what does it not?
#
# <details><summary>Answers</summary>
#
# 1. Use is counted per grant, not per account. An account used daily can carry grants nobody has used in months, and those are the ones an attacker who controls the agent will reach for.
# 2. Together they let one identity finish a process that the design splits between two parties: drafting and sending, changing and approving. Separation of duties lives in identities, not in the user interface.
# 3. It removes the standing grant for the other 29 days and puts an approval and an expiry on the one day. It does not narrow what the job can read on that day; that is a question of scope.
#
# </details>
#
# ## Carry forward
#
# `artifacts/d4_2/identity_review.json` joins the pack beside the architecture review. Lab 4.3
# starts from a supplied evidence set.
