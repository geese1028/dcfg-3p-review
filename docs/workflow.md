# 3P review with four independent roles

## Start a review

> Review each attached 3P procedure independently. Write the report in English. For each document, lock the revision, line numbers, steps, branches, visual evidence and scope. Use only redacted material. Run the four skills below in isolated subagents using the same default model. Only the completeness reviewer may assign points. Deliver a management summary, engineering findings and an audit appendix for each document. Assess document quality only and clearly mark anything unverified.

| Stage | Invoke | Return to the coordinator |
| --- | --- | --- |
| Completeness | `$dcfg-3p-review` | Scores and evidence for ten criteria, four critical defect checks, five engineering checks, counterexamples and formal findings. |
| Specialist review | `$dcfg-3p-discipline` | Select the relevant HVAC, electrical, low-voltage systems or fire protection engineer, or the data center manager. Assign multiple specialists independently when responsibilities cross disciplines. Each records the limits of the evidence, counterevidence, findings and unverified issues. |
| Operator walkthrough | `$dcfg-3p-walkthrough` | The normal path, the exception path after changing one fact, the first point where the operator must guess and the formal findings. |
| Independent synthesis | `$dcfg-3p-synthesis` | Lock the dispositions, mapping to neutral source IDs, a single ranking and the reasons for each cutoff. The coordinator restores the original sources and scores before producing the three levels of the report. |

Each directory contains a `SKILL.md` that can be used independently. For a local installation, add the directories you need to your personal skills directory. Preserve earlier versions separately for comparison. If the client cannot isolate subagents, label the result as four passes in a single context.

## Coordinate the handover and reuse prior reviews

1. Give the first three reviewers the same evidence. Collect their submissions separately without sharing opinions across roles. Use four fields for each formal finding. Record the location, the facts and possible mistaken decision, the smallest document revision, and the paper retest inputs and expected decision. Keep informal observations and evidence limitations as well.
2. For each document, the coordinator assigns neutral IDs and shuffles the formal findings from all three reviews. Keep the ID map, scores and historical results private. The independent reviewer receives only the redacted evidence for that revision, the anonymous findings for that document and the fourth skill. If that same revision has already been reviewed, start here with the three original submissions. A previous combined report cannot replace them.
3. The independent reviewer checks each item against the source, decides its disposition, merges related findings and ranks the resulting list. Explain why the third entry precedes the fourth and the fifth precedes the sixth. Lock the order before seeing test questions and never revise it to match them. The coordinator restores source IDs and scores, verifies the destination of every item and sums the ten scores again. Flag unverified issues that could change a decision with serious consequences separately in the management summary. Keep unknown conditions distinct from established facts.
4. Draw the first three management items and first five engineering priorities from the same formal list. Continue the engineering list through every confirmed finding. The audit appendix must let readers trace each conclusion back to a role and its evidence, and each original finding forward to its disposition. Retain the original completeness score out of 10. To receive full credit, criteria 04, 05 and 06 each need their own verified visual support.
5. For a retest, lock the targets and acceptance criteria in advance. Show the judge only the shuffled four-field findings to assess against the key. Record the smallest groups of evidence sufficient to satisfy each target. For a cutoff of K, a target counts when the first K entries for that document contain an entire sufficient group. If multiple groups qualify, use the earliest rank at which any one group is complete. Preserve gains, losses and disagreements. Coverage is a measure of these targets alone. It cannot establish a definitive risk ranking.

## Report template

### 1. Management summary

- Identify the document, revision, scope, original score, original verdict and the decision most in need of correction.
- For ranks one through three, give the priority, mistaken decision, source location and minimum revision.
- List other P0 findings and critical unverified issues separately. State which evidence is needed and who can supply it.

### 2. Engineering findings

| ID | Priority and reason | Location | Facts and mistaken decision | Minimum revision | Paper retest inputs and expected outcome | Suggested reviewer | Source IDs |
| --- | --- | --- | --- | --- | --- | --- | --- |

Show the first five findings and explain both cutoffs before listing the rest. Distinguish suggested reviewers from roles the document explicitly authorizes.

### 3. Audit appendix

- Record the scope of the material and revisions, the ten original scores, four critical defect checks, engineering checks and counterexamples.
- Include specialist findings, unverified assumptions, walkthroughs and the resolution of disagreements.
- Account for all original findings, merges, splits, unverified items, editorial suggestions, withdrawals, additional evidence and retest requirements.

This report assesses document quality only. Authorized personnel retain responsibility for work permits, incident response and restoration decisions under the applicable controlled procedures.

## Rank and retest by engineering risk

Have the independent reviewer reconstruct each decision that needs revision. When choosing only three changes, assume each selected change has already been made in its smallest effective form. Then compare the remaining independent mistakes. Keep the prerequisites, conflicting evidence, consequences and counterexample for a single decision together. Keep decisions that can fail independently separate. Explain the tradeoffs at ranks three and four, and five and six, for each document.

Assign a separate engineer who has seen no findings to set the benchmark using only the same document evidence. For each document, select the three most important concrete mistaken decisions. Record where each arises, why it matters, which relationships a finding must establish to count, and a counterexample that might be confused with a match. Lock the key before giving it to the blind judge. Weight questions equally. Use the earliest rank by which the full evidence for an answer has appeared. One independent engineer represents one perspective on risk. Target coverage cannot replace a site risk assessment.
