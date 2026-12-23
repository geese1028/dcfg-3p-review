# Review of the Data Center Monitoring Handover SOP

**3.5 / 10 · Return for revision**

DCFG 3P Review · Fictional training sample · Revision unspecified · Document review

Four independent roles contributed to the original review of the [sample SOP](sample-sop.md). Sections 1–5 were readable. No figures, platform documentation or controlled handover procedure accompanied the sample. This review covers the text and the tabletop exercise only.

## 1. Executive summary

Under §4, the incoming operator would mark the exercise in §5 “Confirmed” if the recorded screenshot time matches the clock in the screenshot. Both the screenshot and the record could show the same cached values while the clock shows the handover time. **The recommended result is “Pending review”** until evidence ties both the overview and the active alarm count to samples taken within the permitted time window for this handover.

**P1 · The confirmation rule lacks evidence of data freshness.** Revise §§2 and 4 to identify the sample time for each displayed value and specify the outcome when evidence is missing. The review established one independent defect.

## 2. Engineering findings

### 1. P1 · Cached values can pass as a normal reading at shift change

[sample-sop.md](sample-sop.md) §§1–5 · Suggested reviewers include the monitoring specialist and shift supervisor · Sources W1, L1 and C1

**How the error occurs.** When the window returns to view, it displays the cached overview until new data arrives. Both the cached and refreshed displays can show “Normal” with zero active alarms. In either case the record can match the screenshot and the independent clock can show the handover time. The latest sample time on the detail view alone cannot establish that both values in the screenshot reflect that sample. Section 5 leaves the two cases indistinguishable. Section 4 confirms both.

**Why P1.** Section 4 allows the operator to confirm the record without evidence of when the displayed values were sampled. No second check catches the unsupported conclusion before handover. The read-only exercise gives no evidence that an incorrect decision would directly interrupt service.

**Minimum revision.** In §2, record the screenshot time separately from the sample times. Attach evidence linking the overview and the active alarm count in that screenshot to their respective sampling cycles. In §4, define the acceptable range of sample times relative to shift change. Mark the handover “Confirmed” only when all existing conditions hold and both samples can be verified as falling within that range. Otherwise mark it “Pending review.”

**Tabletop retest.** Start with §5. Assume the recorded screenshot time matches the clock in the screenshot unless a test specifies otherwise. After the confirmed case, reset to that case before changing each individual condition.

| Test case | Expected result under the revision |
|---|---|
| Use §5 as supplied. | Pending review |
| Add only evidence of a cached sample outside the permitted time window. | Pending review |
| Add only the latest sample time from the detail view. | Pending review |
| Meet the existing conditions and link both displayed values to samples within the permitted time window. | Confirmed |
| From the confirmed case, remove the evidence for the overview. | Pending review |
| From the confirmed case, remove the evidence for the alarm count. | Pending review |
| Keep the alarm count current but link the overview to a sample outside the permitted time window. | Pending review |
| Keep the overview current but link the alarm count to a sample outside the permitted time window. | Pending review |
| Make the screenshot and record disagree. | Pending review |
| Change the overview to an abnormal state in both the screenshot and record. | Pending review |
| Show a nonzero active alarm count in both the screenshot and record. | Pending review |

There is only one confirmed finding, so the ranking cutoffs at three and five do not apply.

## 3. Audit appendix

### Raw completeness scores

| Criterion | Score | Evidence and gaps |
|---|---:|---|
| 01 Document identification | 0 | The title and §1 identify the task. No unique controlled identifier distinguishes this document from others with the same title. |
| 02 Site and system boundaries | 0.5 | Sections 1, 3 and 5 describe the shared read-only window as it returns to view, the cache and the source of the sample time. They give no way to verify that the overview, alarm count and detail view cover the same monitored scope and sampling cycle. |
| 03 Preparation | 0.5 | Sections 1, 2 and 4 assign recording to the outgoing operator and comparison to the incoming operator, with read-only access. They leave open who verifies the refresh and who handles unmet prerequisites. |
| 04 Steps and expected results | 0.5 | Section 4 directs the incoming operator to compare the screenshot and record and gives two outcomes. The decision omits the cached and refreshed states described in §3. No flowchart connects the checks to the outcomes. |
| 05 Contemporaneous records | 0.5 | Sections 2 and 5 tie the displayed status and alarm count to the screenshot clock. The record cannot be traced to the underlying samples, review time or responsible individual. No annotated example shows where to find that evidence. |
| 06 Nonconformities and recovery | 0.5 | Section 4 leaves discrepancies “Pending review.” It omits uncertain data freshness, who retains responsibility and what evidence closes the review. No diagram shows these branches. |
| 07 Emergency escalation | 0 | Section 4 assigns a handover status only. It does not connect observable abnormalities to an initial response, an emergency procedure or a role that receives escalations. The applicable escalation criteria remain unverified. |
| 08 Notification and handover | 0.5 | Sections 2 and 4 identify what is handed over and who checks it. They do not distinguish checking a status from accepting responsibility. The effective time of transfer, acknowledgment and ownership of follow-up during review are unspecified. |
| 09 Revision control | 0 | The document gives no review triggers, revision history or requirements for updating copies. Any separate controlled policy remains to be verified. |
| 10 Training and revision | 0.5 | Sections 2, 4 and 5 present the decision after the window returns to view, the observations and a blank result field. The exercise lacks a record linking each issue to the revision, the person who retested it, the outcome and any necessary retraining. |
| **Total** | **3.5 / 10** | |

Criteria 04, 05 and 06 each lack verifiable visual evidence. Each therefore has a ceiling of 0.5 points even when the text meets the half-point requirements.

### Four critical defect checks

- **Applicable baseline.** Sections 1, 3 and 5 establish the scope and initial state. The acceptable timing of a sample relative to handover remains unknown. The sample does not establish whether the site has a baseline.
- **Key decision without a verifiable observation.** Confirmed defect. Section 3 mentions a sample time, but §4 permits confirmation from two records of the same display and an independent clock. Section 5 cannot establish whether the displayed data had refreshed.
- **Recovery without a defined endpoint.** Section 4 provides a holding state of “Pending review.” The read-only task makes no irreversible change that would require reversing the steps. Conditions for resuming the review are still missing.
- **No identified recipient.** Section 4 assigns the check to the incoming operator, so the evidence does not support a finding that there is no recipient. Responsibility during review and the terms of transfer remain unspecified.

**Counterexample to the confirmation rule.** Use two paper records with identical fields, sign-offs and handover clock readings. Both screenshots and records show “Normal” with zero active alarms. Vary only the sampling cycle behind the displayed values. Case A uses a verified fresh sample that meets the handover criteria. Case B uses the previous cached sample. Section 4 confirms both. The revision confirms only A. Section 5 does not say which sampling cycle supplied the values.

### Specialist review and operator walkthrough

The sample gives no revision number. The review asks whether the shared read-only window establishes monitoring status at shift change. The outgoing operator records the displayed values. The incoming operator applies §4.

Check the display documentation for the platform version used in the exercise and the applicable handover timing rules. Establish whether the latest sample time in the detail view covers both displayed values in the screenshot and which sample times qualify for this handover.

#### Case A · New data arrives before capture

1. **Sections 1 and 5.** As the incoming operator, I have the read-only window, the screenshot and the handover record. The status field is blank. I must apply §4 to a record intended to describe monitoring status at shift change.
2. **Sections 2 and 3.** The window first displays the cached overview. For this walkthrough, assume that new data for the handover arrives before capture. The refreshed display still shows “Normal” with zero active alarms. The outgoing operator copies both values and the clock reading from the upper right of the window, then gives me the record and screenshot. I cannot tell from those materials that the refresh occurred.
3. **Sections 4 and 5.** Both materials show “Normal” and zero active alarms. The screenshot clock shows the handover time. Assuming the screenshot time in the record also matches, I enter “Confirmed” under §4 and finish. The next shift has matching materials and a decision, with no way to trace the overview to its sample time.

#### Case B · Only the arrival time changes

Delay the new data in §3 until after the decision. The window still shows the cached “Normal” status and zero active alarms. The independent clock has reached the handover time. Under §2, the outgoing operator copies the same values as in Case A. I receive identical materials and §4 still directs me to enter “Confirmed.” The “all other cases” provision misses this branch. The next shift cannot tell whether the system sampled the monitoring state at handover. This example requires no assumption that an alarm actually occurred.

**First unsupported judgment.** In §4, does agreement between the screenshot and record establish that the display reflects conditions at shift change? Both paths allow the operator to complete the form. The error occurs when “Confirmed” closes Case B. Section 5 alone cannot establish which display the screenshot captured.

**Open questions.** Before using the detail timestamp as evidence, verify its relationship to both values in the screenshot and establish which sample times qualify. Section 5 does not separately state the screenshot time entered in the record. Both walkthroughs assume it matches.

### Sources and disposition

**C2 remains open.** Section 1 limits the record to monitoring status. Section 4 assigns a status, and the blank field in §5 gives no evidence that responsibility has changed hands. The document leaves follow-up duties unspecified while review is pending. The shift supervisor should check the handover procedure, review assignments and acknowledgment of receipt. Until the transfer conditions are established, the review cannot conclude that recording a status counts as accepting responsibility.

#### C1 · Completeness review · Merged into engineering finding 1

**Evidence from §§2–5.** Both the screenshot and the transcription can faithfully reproduce a cached display. The clock establishes the capture time. The latest sample time on the detail view alone cannot establish that the overview and alarm count in that frame have refreshed.

**Revision.** Define the applicable timing criteria. For the same window, link each displayed value to its sampling cycle and record capture and sample times separately. Require §4 to verify each link and keep the result “Pending review” if either check fails or cannot be completed.

**Retest.** Repeat Cases A and B and the original §5 exercise. Only A with supporting evidence should pass. Remove the link for the overview and then, in a separate run, the link for the alarm count. Neither run should pass. Retain the checks for mismatched records and nonzero alarms.

#### C2 · Completeness review · Pending verification

**Evidence from §§4–5.** The procedure assigns no follow-up responsibility for “Pending review.” The incoming shift might interpret a recorded status as acceptance of responsibility.

**Proposed revision.** Separate the status decision from acknowledgment of receipt. Identify the responsible role during review, where to direct a review or escalation, the evidence required and when acceptance takes effect.

**Retest.** Simulate a pending review and a successful check with no acknowledgment. In each case the current responsible role should be identifiable and the transfer should remain unconfirmed. Once the missing evidence is supplied, repeat §4.

#### L1 · Monitoring systems review · Merged into engineering finding 1

**Evidence from §§1–5.** The cached and refreshed displays can both show “Normal” with zero active alarms as the window returns to view. The independent clock can show the handover time in either case, and the screenshot and record can agree. Section 4 confirms both cases. Section 5 gives no evidence to distinguish them.

**Revision.** In §2, record the sample times and evidence linking them to the captured overview and alarm count. Keep the existing §4 checks and require both values to meet the handover timing criteria. Missing evidence, uncertain links or samples outside the permitted time window should yield “Pending review.”

**Retest.** Start each run with §5. The original record without sample evidence and a record supported only by an expired cached sample should both remain “Pending review.” With all existing conditions met, “Confirmed” requires evidence linking both displayed values to qualifying samples.

#### W1 · Shift operator walkthrough · Merged into engineering finding 1

**Evidence from §§1–5.** The window displays the cache first and the clock runs independently. The handover record and screenshot can come from the same cached display. Agreement establishes transcription accuracy. Section 4 nevertheless allows the operator to confirm that the old display represents the state at shift change.

**Revision.** In §2, record the sample times and evidence tying them to the overview and alarm count shown in the screenshot. Specify that the upper-right clock gives the capture time only. Retain the existing §4 conditions and verify the samples against explicit handover timing criteria. Missing, untraceable or out-of-range evidence should yield “Pending review.”

**Retest.** Walk through §4 with two sets of matching screenshots and records showing “Normal,” zero active alarms and matching capture times. The first set links the display to qualifying samples and should be “Confirmed.” The second set has only an expired cached sample and should remain “Pending review.” Hide the sample evidence and repeat with §5 alone. The result should again be “Pending review.”

This review makes no finding that a site abnormality occurred or that anyone signed off in error. The score and tabletop retests confer no authority to perform work on site.
