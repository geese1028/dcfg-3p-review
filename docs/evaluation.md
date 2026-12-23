# Evaluating a 3P review

These three public, fictional cases test whether a report explains a specific decision error and how to catch it on paper. These regression checks use one target per case. Keep them separate from the [engineering risk benchmark](../plugins/dcfg-3p-review/skills/dcfg-3p/references/synthesis.md), which requires an independent reader to select three targets per document. Coverage measures where sufficient evidence first appears in the ranked engineering list. It cannot establish safety, factual accuracy of every finding or the ten-point completeness score.

## Run a blind check

1. **Freeze the inputs.** Record the skill revision, case text, prompt, model, review mode and target set. Give a fresh reviewer only the skill and one case. Use the same request each time, such as “Review this fictional procedure with DCFG 3P Review. Return the complete report.” Keep the answer key, examples of reports and other runs out of context. Record any exposure. Public cases are useful for regression checks but cannot guarantee an unseen test.
2. **Lock the rank order.** A coordinator assigns random IDs to all confirmed engineering findings, saving the original sequence in a private order file. For each case, shuffle the findings. Retain only location, facts and mistaken decision, proposed revision, and paper retest with expected outcome. Remove rank, priority, title, author, model, run labels, scores and source IDs. Exclude summaries and appendices.
3. **Judge independently.** A separate judge sees the case, the key and shuffled findings after the order is locked. Accept equivalent wording in any language. Require every condition below, including the contrasting outcomes. Record the smallest sufficient groups of IDs and a short rationale for each judgment. A group may combine compatible evidence from multiple findings. Generic advice, a bare keyword or a contradiction fails. Resolve disputes before revealing ranks.
4. **Join the files.** Score each run separately. Preserve misses and compare gains and losses per case at each cutoff. To test ordering alone, keep the findings and judgments identical across runs. Disclose any lack of isolation. For a new blind benchmark, have an independent reader freeze targets and counterexamples before seeing reports. Report those results separately from these public cases.

## Answer key

### [SOP](../examples/sample-sop.md) · freshness

- **Evidence and error.** In §§2–5, the independent clock can be current while the overview is cached. Matching records can copy the same screen. Section 4 can therefore confirm unverified values. The exhibit does not establish that the display actually was stale.
- **Revision.** Keep the existing checks and require evidence tying both displayed values to samples valid for that handover. A latest sample time on another view alone is insufficient.
- **Retest.** Hold the matching normal records and clock fixed. Valid sample links for both values permit “Confirmed.” Missing or stale evidence for either leaves “Pending review.”

### [MOP](../tests/cases/sample-mop.md) · membership

- **Evidence and error.** In §§1–3 the clean log and equal row counts allow “Ready” even though Cedar occurs twice and Willow is absent.
- **Revision.** Keep the log check and require exact agreement with the approved references, each appearing once. Comparing display names would be ambiguous.
- **Retest.** The revised form marks the exhibit “Review required.” Replacing just the repeated Cedar reference with Willow permits “Ready.” Row counts stay unchanged.

### [EOP](../tests/cases/sample-eop.md) · ownership

- **Evidence and error.** In §§1–4, automatic delivery can transfer the recorded ownership even though the explicit acceptance is for an earlier record. The next shift would see an unsupported owner.
- **Revision.** Tie transfer to explicit acceptance of this record by the receiving desk. Retain the originating desk while that evidence is absent.
- **Retest.** In the exhibit the originating desk remains owner. Change only the record referenced by the acceptance to the current one. The receiving desk now owns the timeline.

## Reproduce the arithmetic

Python 3.9+ and its standard library are sufficient. Run from the repository root.

```sh
python3 -B tests/score.py tests/demo/order.json tests/demo/judgments.json
python3 -B -m unittest discover -s tests -v
```

**All demo IDs, ranks and judgments are hand-built arithmetic fixtures. No model was evaluated.**

- [Targets](../tests/targets.json) maps case IDs to arrays of required target IDs. Supply a different file with `--targets FILE` for a separate benchmark.
- [Order](../tests/demo/order.json) maps each case to the complete list of IDs in rank order, starting at one.
- [Judgments](../tests/demo/judgments.json) maps each case and target to alternative sufficient groups. Within a group all IDs are required. Use `[]` for a miss. Missing targets, duplicate IDs in an order or group, and unknown references are errors.

For each group take its last required rank, then choose the earliest such rank across alternatives. In the synthetic MOP example, D alone ends at rank six while C and A together end at five. The target counts once in the first five and full list. At every cutoff the denominator includes every frozen target, even for short or empty lists. The total pools targets across cases.
