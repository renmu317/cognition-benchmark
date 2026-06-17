# Two Evaluations of an R/I (World-Rule / Identity) Conversational Structure

**An exploratory study: design, execution, and an honest accounting of its limits**

> Author: Ren Mu  |  Date: 2026-06  |  Type: Exploratory (not confirmatory)
>
> **AI-use disclosure**: The theoretical framework, the core judgments, and all conclusions in this study were proposed and decided by the author. Experiment execution, document organization, and part of the methodological discussion (e.g., identifying confounds) were assisted by an AI tool (Claude). All key judgments — including the redirection of the research question, the rulings on whether a control arm was valid, and the corrections of the author's own misreadings — were reviewed and decided by the author.
>
> **In one sentence**: I placed a single cognitive-intervention component (R/I) into two different experiments — one on a model, one on humans — with different hypotheses. Neither produced a clean positive result, but along the way I identified and handled a series of confounds and honestly bounded what can and cannot be concluded. The value of this report lies in demonstrating evaluation and experimental method, not in whether the result supported the hypothesis.

---

## 1. Background: what R/I is, and why only it is tested

Many AI dialogue systems can give correct advice, yet users "know it but don't change." I integrated a cognitive framework describing how a person updates their world-model and ultimately acts. Most of its components are borrowed from existing theory (Bayesian belief updating, prediction error / Gap, causal reconstruction, double-loop learning, identity-based resistance).

The only **new component** that needs testing is **R/I — the world-rule (R) and identity (I) layer**: guiding a person to state, in their own words, a rule they have long believed but never examined — a rule about who they are or how the world works. This study tests only this one component, because only it is new; the borrowed parts need no proof from me.

---

## 2. Two different experiments, two different hypotheses

**This is the structural core: R/I was placed into two experiments that do not test the same thing.**

| | Experiment 1 (model) | Experiment 2 (human) |
|---|---|---|
| Medium | Large language model | Real human dialogue |
| Mode | Direct Q&A | Reflective causal questioning |
| **Hypothesis** | Can the R/I structure push the **model into deeper reasoning** (seeing the true cause, finding the key gap under distraction)? | Can the R/I structure get a **person to claim a belief and break a past assumption** — and can that claiming become the **starting point of action**? |
| Result | **Negative**: no clear gain; hypothesis not supported | **Partially supported, contaminated**: supports that a person can be led to claim R/I, but whether it converts to action was not tested |

**Note**: Both experiments use the same R/I structure but ask two different questions. Therefore **the result of one cannot corroborate the other** — they are two separate, independently incomplete explorations.

---

## 3. Experiment 1: Model (direct Q&A)

**Design**: Three arms — A0 baseline / A1 active placebo (equal length, generic, forbidden to touch R/I) / A2 with R/I. Core comparison A2 − A1. Blind scoring, scorer ≠ tested model, length difference < 10%. The test set included plain items and "strong-decoy + key-clue-requires-inference" deep items.

**Results**:
- On most items all three arms penetrated; A2 showed no gain. **The baseline model already reasons deeply on its own**: it sees the true cause directly, and even under a decoy it finds the gap via the key clue.
- The single deep item where A2 showed a gain appeared **on only one model, vanished on another, and did not replicate.**

**Conclusion**: **The hypothesis "R/I makes the model deeper" could not be supported. The likely reason is that the model already has the reasoning capacity and does not need the R/I structure.** This rules R/I's potential value out of the *model* side: for getting an AI to do cognitive analysis itself, R/I adds no technical gain.

---

## 4. Experiment 2: Humans (reflective questioning)

**Design**: Three groups — C bare model (direct answers) / B reflective guidance stopping at the concrete level (no R/I) / A reflective guidance ascending to R/I. Key comparison A − B = the net contribution of R/I (not "dialogue vs. no dialogue").

**Double-blind (key)**: (1) **Subject-blind** — subjects were only told they were "trying an AI dialogue tool"; they did not know the grouping, the order, or whether reaching R/I was the goal, and therefore **could not comply with or please a "reach R/I" target** (they didn't know one existed); (2) **Rater-blind** — transcripts were de-identified, stripped of group labels, and randomly numbered before behavioral signals were judged.

**"True signal"** is defined as: under the double-blind condition above, the subject — not knowing the goal of the conversation — **spontaneously states** a previously unseen belief about themselves at the identity/rule level. Note this is *not* an "extracted" or elicited belief: because subjects were blind, the signal is spontaneous and non-compliant, which rules out the confound of "reaching R/I to satisfy the experiment's goal."

**4.1 The three-group contrast**:
- **C (direct answers)**: the opposite of the model — **the person receives the answer, thinks little, shows little emotion, does not continue.**
- **Once switched to reflective questioning, both A and B brought people into deep engagement** (deep dialogue itself works).
- **But only Group A's data supports a person reaching R/I** (claiming a rule about themselves).

**4.2 A symmetric comparison (Experiments 1 and 2 together)**:

| | "Direct answers" | "Reaching depth / R/I" |
|---|---|---|
| Model | Effective (reasons deeply on its own) | Reaches it without R/I |
| Human | Ineffective (does not move) | Needs reflective questioning to enter; only Group A (with R/I) supports reaching R/I |

→ **R/I's value is not on the "model" side (models reason deeply natively), but possibly on the "human" side — a person needs to be reflectively guided to even reach a belief claim.**

**4.3 Confounds identified and handled during execution** (the main methodological content):

| Confound | How it showed up | Handling |
|---|---|---|
| Topic confound | Different subjects brought different problems; A/B incomparable | Same subject, verbatim-identical question for A and B |
| Order contamination | Same person did A then B; the later one is advantaged | Counterbalanced with two pairs in **opposite order** (6th-grader B→A, 7th-grader A→B) |
| Control-arm leakage | Group B sometimes slid into R/I, sometimes became "bare advice-giving" | Hardened B's prompt (forced stop point + word-level red lines + per-turn self-check); scanned red-line words after each run |
| Scoring contamination | Judging by "size of reaction" is contaminable | Switched to the order-robust fingerprint "self-claimed identity rule" |
| Subject bias | Subjects were family/acquaintances/children, likely to please A | Pre-declared "an A-win is suspect; only an A-no-win is credible"; attempted to include an adult subject |

**4.4 Core reading after counterbalancing order**:

| Metric layer | A vs B | Confidence |
|---|---|---|
| **Self-claimed identity-level rule** | **A > B**: consistent across both opposite orders — appears only under A, B never produces it (even when B digs deeply) | Higher (holds after counterbalancing) |
| Feeling motivated / generating ideas on the spot | A ≈ B: order-driven; B can do it too | B is not weaker than A here |
| **Real action after the conversation** | **Not tested** | — |

**4.5 Adult sample**: With one adult subject (age 66, 14-year immigrant, chronic financial hardship, loss-side), Group A guided them to claim a deep rule about "how the world works" — the strongest single self-claim in all the data, partially easing the "all subjects are children" generalizability limit. (The B arm of this pair drifted into "bare advice-giving" and did not constitute a valid control.)

---

## 5. Limitations and threats to the conclusions (listed openly)

**The first three threats would immediately expose any dishonest "success" narrative, so they are stated up front:**

1. **The two experiments do not corroborate each other**: they test different hypotheses (model-depth / human belief-claim), are each incomplete, and together do not form a coherent chain of evidence.
2. **The core claim has zero evidence throughout**: what the R/I framework truly asserts is "R/I claim → action." Neither experiment touched "action," so this claim is currently **neither supported nor refuted — it is untested.**
3. **"Reflective vs. direct Q&A" is an uncontrolled variable**: Experiment 1 used direct Q&A, Experiment 2 used reflective questioning. The ideal would be a 2×2 (model/human × direct/reflective); only the diagonal two cells were run. So the contrast "R/I useless on model, A reaches R/I on humans" is confounded with questioning mode and cannot be cleanly attributed to "model vs. human."

**Other exploratory limitations (normal; stating them is professional):**
4. Small samples (most cells n = 1); subjects are children and acquaintances → **pleasing bias + non-generalizable.**
5. Model-experiment item-design flaw: key clues often written too plainly, letting the baseline penetrate — so the negative result is partly inseparable from "items too easy."
6. Control arm B's execution reliability ≈ 60% (2 of 5 B runs had execution problems).
7. The **category boundary itself** between "self-claimed identity rule" and "deep concrete attribution" is fuzzy — although rating was blind (de-identified, randomly numbered, which reduces rater bias), the criterion for "what counts as reaching R/I" still leaves interpretive room, and different raters might draw the line differently.

---

## 6. Next step: testing the untested core claim (action)

What Experiment 2 really wants to verify is whether **the belief-claim produced by Group A becomes the starting point of action** (the claim is the end of the first half and the hinge into the second). This hinge was never tested. A minimal control is designed (pending execution):

- One person per group, randomly assigned A or B; identical flow, diverging only at "ascend to R/I vs. stop at the concrete level";
- A **verbatim-identical** closing question asks the user to state one concrete action for the coming week;
- A **blind** follow-up 7 days later checks whether that commitment was kept; compare A/B **action-completion rates** and the "claim → action" conversion rate;
- 5–8 per group, aiming to read the **direction of the effect** and decide whether a larger sample is worth running — not to prove.

**The crux (identified, unsolved)**: how to observe that "action actually happened" and distinguish it from "would have done it anyway" — this determines whether the experiment is feasible.

---

## 7. What this study demonstrates (independent of the result)

Whether R/I is ultimately confirmed, refuted, or left suspended for lack of sample, this study fully demonstrates:
- Operationalizing a vague concept into a testable hypothesis, and separating the "original component" from the "borrowed parts" so only the original point is tested;
- Designing a **multi-arm control + active placebo** to isolate a net effect;
- Identifying and handling a **chain of confounds** during execution (topic, order, control leakage, scoring, sample bias);
- Distinguishing **exploratory from confirmatory** work, and stating precisely "this is a hint, not a proof, and proof would require X";
- **Trusting the data when it ran against expectation**, and **correcting one's own misreadings** (e.g., once read the order-contamination direction backwards, once mistook the two experiments for one — both caught on review).

> An exploratory study that honestly marks its own limits beats a "successful" study that overstates. This report is written on that principle.

---

## Appendix: Supporting files
- Per-batch human-trial observation log (batches 1–13): `照见V4_真人实验观察记录.md`
- Three-children A/B comparison matrix (with order-counterbalancing table): `照见V4_三个孩子AB对照矩阵.md`
- Three-arm prompts (model / human / English / hardened-B), test set, reproducible runner (`run_benchmark.py`): see the master index `0_照见V4研究_总索引与文件地图.md`
