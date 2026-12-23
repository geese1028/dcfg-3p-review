# DCFG 3P Review

[Download plugin](https://github.com/geese1028/dcfg-3p-review/raw/refs/heads/main/downloads/dcfg-3p-review.zip) · [Download four skills](https://github.com/geese1028/dcfg-3p-review/raw/refs/heads/main/downloads/dcfg-3p-skills.zip) · [Sample report](examples/sample-report.md)

Review a data center **SOP** (standard operating procedure), **MOP** (method of procedure) or **EOP** (emergency operating procedure). Find decisions the text allows without enough evidence, propose the smallest useful revision and test it on paper.

**Would you accept this handover?** The screenshot says “Normal,” the alarm count is zero and the time is correct. The record matches. But the display can load cached values while its clock keeps running. What proves that *both* readings belong to this shift change?

The [fictional SOP](examples/sample-sop.md) earns **3.5/10** in the [worked review](examples/sample-report.md). Three reviewers flagged the same decision. The report merges their evidence into one P1 finding. Its retest changes only the data freshness evidence and checks whether the handover decision changes.

## Try it

Follow the [Codex and ChatGPT setup guide](https://datacenterfieldguides.com/blog/dcfg-3p-review#run-your-first-review). Then [compare the original and revised handover rules in 11 test cases](https://datacenterfieldguides.com/blog/dcfg-3p-review-example#tabletop-retest). The [AI Auditor guide](https://datacenterfieldguides.com/ai-auditor) explains when to review a written procedure and when to check a test report or monitoring log.

### Codex

With a [Codex CLI that supports plugins](https://developers.openai.com/plugins/build/plugins), add this repository and install the plugin.

```sh
codex plugin marketplace add https://github.com/geese1028/dcfg-3p-review.git
codex plugin add dcfg-3p-review@dcfg
```

Open a new session and try the built-in example without sharing a file.

> $dcfg-3p-review:dcfg-3p Review the fictional handover example in English. Show the score, ranked findings, evidence and retest. State whether the reviewers were isolated.

For your own review, select a redacted procedure and its relevant page images. Specify the revision and ask for the full report. To recheck a change, provide both versions and the previous findings.

### ChatGPT or another client

- **ChatGPT web.** If [your workspace allows ZIP imports](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt), open Plugins → Add ZIP file and choose [dcfg-3p-review.zip](https://github.com/geese1028/dcfg-3p-review/raw/refs/heads/main/downloads/dcfg-3p-review.zip). Select DCFG 3P Review and ask for the fictional example. The repository source archive has a different layout.
- **Separate reviewers.** Extract [dcfg-3p-skills.zip](https://github.com/geese1028/dcfg-3p-review/raw/refs/heads/main/downloads/dcfg-3p-skills.zip) and add the four directories to your client's skills directory. Each contains a complete role. Follow the [coordination guide](docs/workflow.md) or the sequence below.
- **Manual use.** Supply the [instructions](plugins/dcfg-3p-review/skills/dcfg-3p/SKILL.md) with their [references](plugins/dcfg-3p-review/skills/dcfg-3p/references) to a capable model. The instructions, scoring criteria and reports use English throughout.

## What each reviewer receives

| Role | Task |
| --- | --- |
| [Completeness](plugins/dcfg-3p-review/skills/dcfg-3p/references/review.md) | Apply the [ten scoring criteria](plugins/dcfg-3p-review/skills/dcfg-3p/references/scoring.md), five engineering checks and four conditions requiring revision. Only this role scores. |
| [Specialist](plugins/dcfg-3p-review/skills/dcfg-3p/references/discipline.md) | Test the technical assumptions and handoffs from the relevant HVAC, electrical, low-voltage systems, fire protection or site management perspective. |
| [Operator](plugins/dcfg-3p-review/skills/dcfg-3p/references/walkthrough.md) | Walk through a favorable case, then change one fact. Identify the first decision the operator cannot support. |
| [Synthesis](plugins/dcfg-3p-review/skills/dcfg-3p/references/synthesis.md) | Check counterevidence, merge duplicate decisions and rank the remaining findings by the risk each revision can still prevent. |

Give the first three reviewers the same evidence in separate contexts. Shuffle their findings and withhold roles, scores and ranks from the fourth reviewer until the order is locked. Then restore the source map. A single model performing four passes must disclose that limitation. Installing the plugin alone does not guarantee isolation.

Each criterion earns **0, 0.5 or 1**. Criteria 04 (steps and expected results), 05 (records) and 06 (nonconformance and rollback) each require a relevant, verified visual for full credit. Text alone earns at most half credit on each. An unreadable figure remains unverified. A confirmed critical gap can require revision at any total.

The same ranking drives a management summary of up to three decisions, a full engineering list highlighting the first five and an audit appendix. Additional P0 findings and critical unknowns remain visible. Each finding gives a location, the unsupported decision, a revision and a paper test with the expected result.

## Verify or change the method

The plugin contains instructions and reference files. There is no DCFG review server, private scoring API, telemetry or bundled model. Your chosen client and model provider may process files and charge for usage. Use approved, redacted materials only. Keep real procedures, reports and credentials out of public issues and contributions. This is document review. Field decisions remain with authorized personnel.

The [evaluation guide](docs/evaluation.md) includes fictional [SOP](examples/sample-sop.md), [MOP](tests/cases/sample-mop.md) and [EOP](tests/cases/sample-eop.md) cases. The script measures top-three, top-five and full coverage **after** independent semantic judgments. Its demo numbers are arithmetic fixtures.

Edit the role texts under [references](plugins/dcfg-3p-review/skills/dcfg-3p/references) and the standalone metadata under [roles](roles). Both archives use those same texts. Rebuild and check them with Python 3.9+ and its standard library.

```sh
python3 tools/build.py
python3 tools/build.py --check
python3 -B -m unittest discover -s tests -v
python3 -B tests/score.py tests/demo/order.json tests/demo/judgments.json
```

From a local checkout, use `codex plugin marketplace add .` in place of the remote marketplace command.

[MIT License](LICENSE) · [Data Center Field Guides](https://datacenterfieldguides.com)
