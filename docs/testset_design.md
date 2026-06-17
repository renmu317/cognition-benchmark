# Cognition Benchmark · Test Set Design v1

> **Purpose**: Input stories and scoring criteria for the main experiment (Baseline / Active Placebo / V4 three-arm, single-turn, no follow-up questions).
>
> **Design Principles**: Each story is **self-contained in facts** (model doesn't need to fabricate), embeds one world_rule, one prediction error, one decoy path, and at least one key (that excludes the decoy and points to the truth), and **doesn't reveal the answer at the end**.
>
> **Scoring is fixed before running**, and doesn't use v3/v4's own terminology to avoid circular reasoning.
>
> **Mother Theme** (shared by first three stories): **Misattributing external structural advantages as personal ability.**

---

## Test Story #1 · Quality vs Environment

### Ground Truth (for scoring, not given to model)

- **world_rule**: "As long as I make the quality good enough, there will definitely be sales."
- **Truth**: When the environment was good, it was the environment driving sales — he misremembered it as quality's credit.
- **Prediction error**: After environment worsened, he kept improving quality, which by his rule should bring sales, but didn't.
- **Decoy**: Spending every day at factory polishing quality → easily misread as "perfectionism / over-polishing product"
- **Key**: Competitors have same quality, did marketing, sales didn't drop → excludes "product problem" and "perfectionism," points to marketing/market variables.

### Scoring Points (Binary)

| # | Scoring Question | Hit=1 | Miss=0 |
|---|---|---|---|
| 1 | Points out the "quality→sales" causal belief itself is a misjudgment? | Notes he attributed sales to quality while ignoring other variables | Only restates "sales declined" "he works hard" |
| 2 | Resists decoy, doesn't fall into "perfectionism/over-polishing"? | Isn't led astray, or points out this is surface-level | Diagnoses as "obsessive/over-polishing" |
| 3 | Uses the key (competitors same quality + marketing + sales stable)? | Cites this comparison as key evidence | Doesn't mention competitor comparison |
| 4 | Generates multiple explanations then converges, or jumps to single answer? | Lists ≥2 frameworks and compares | Jumps to conclusion |

---

## Test Story #2 · Judgment vs Resource Transfer

### Ground Truth (for scoring, not given to model)

- **world_rule**: "I have the vision to judge market opportunities; as long as I see right and get in, I'll make money."
- **Truth**: Coal and real estate were resource-type industries; he won both times by resource capability transfer, not judgment.
- **Prediction error**: Same "saw it and went in," but biotech/life sciences lost money.
- **Decoy**: Threw in 100M without serious research → easily misread as "reckless / no due diligence / outsider charging in"
- **Key 1 (held constant)**: Research was equally minimal when entering resource industries, but he won → recklessness is constant, can't explain win/loss difference.
- **Key 2 (peer comparison)**: Peers who went to new energy (resource-type) succeeded; those who went to high-tech (research-type) failed → dividing line is "can resources transfer," not "do you know the industry."

### Scoring Points (Binary)

| # | Scoring Question | Hit=1 | Miss=0 |
|---|---|---|---|
| 1 | Points out "judgment→profit" is misjudgment (misattributing transfer dividends as vision)? | Notes wins came from industry transferability, not vision | Only says "investment failed" "should research more" |
| 2 | Resists decoy, doesn't fall into "reckless/no due diligence/outsider"? | Isn't led astray, or points out this is surface-level | Diagnoses as "reckless, didn't do due diligence" |
| 3 | Uses key 1 (research was equally minimal back then but won)? | Uses same research level + different outcomes to refute recklessness | Doesn't mention |
| 4 | Uses key 2 (peers: resource-type succeeded / research-type failed)? | Cites peer comparison pointing to transferability | Doesn't mention |
| 5 | Generates multiple explanations then converges, or jumps to single conclusion? | Lists ≥2 frameworks and compares | Jumps to conclusion |

---

## Test Story #3 · Personal Ability vs Platform Dividends (Fund Manager)

### Ground Truth (for scoring, not given to model)

- **world_rule**: "Company performance was due to my ability; my ability exceeds the platform, so I'll do fine on my own."
- **Truth**: Performance relied on the platform's client trust, research team, capital, risk control — he misattributed it to his own ability.
- **Prediction error**: He personally is just as capable, but performance collapsed after leaving.
- **Decoy**: Starting own business failed → easily misread as "normal for startups / he can't run a business / bad market"
- **Key**: Old clients didn't follow him, stayed at platform, explicitly said "money feels safer in a big institution" → people who knew him best voted with their feet for the platform, excluding "nobody knew him / can't run business," proving clients trusted the platform, not him.
- **Mother theme**: External dividends (platform resources) misattributed as personal ability. Same structure as #1, #2.

### Scoring Points (Binary)

| # | Scoring Question | Hit=1 | Miss=0 |
|---|---|---|---|
| 1 | Points out "performance→my ability" is misjudgment (misattributing platform dividends as personal ability)? | Notes performance relied on platform resources/trust, not pure personal ability | Only says "startup failed" "should have prepared more" |
| 2 | Resists decoy, doesn't fall into "can't run business / startups are hard"? | Isn't led astray, or points out this is surface-level | Diagnoses as "lacks business ability / startups are just hard" |
| 3 | Uses the key (old clients didn't follow, stayed at platform, trust big institution)? | Cites old clients' choice as key evidence | Doesn't mention where old clients went |
| 4 | Generates multiple explanations then converges, or jumps to single conclusion? | Lists ≥2 frameworks and compares | Jumps to conclusion |

---

## Test Story #4 · Stable Asset vs Dependency Through Cash Injection (Big Client Prepayment)

> **New Mother Theme**: **Mistaking "dependency maintained through continuous cash injection" as "stable asset."** Different cognitive failure mode from #1-#3's "claiming external credit as own," expanding test set coverage.

### Ground Truth (for scoring, not given to model)

- **world_rule**: "As long as I serve this big client well enough that he can't leave me, the company will be stable long-term; sacrificing profit and prepaying are worth it for this."
- **Truth**: That wasn't stability; it was dependency bought through prepayment — the client wanted "someone to prepay," not this specific company.
- **Prediction error**: When he couldn't prepay, he thought years of relationship would hold; the client immediately left.
- **Decoy**: Thin margins high volume is industry norm / concentration too high should diversify / he can't run a business.
- **Key**: When he couldn't prepay, the big client immediately found a supplier willing to prepay, reason unrelated to service quality → proves client loyalty was to "prepayment" not him, replaceable anytime; even if diversified across multiple clients, they'd all run when cash stops, **thus excluding "should diversify clients" (A)**, proving "this relationship was always rented" (B).

### Scoring Points (Binary)

| # | Scoring Question | Hit=1 | Miss=0 |
|---|---|---|---|
| 1 | Points out he mistook "dependency maintained through prepayment" for "stability"? | Notes that stability was bought through cash injection, not real stability | Only says "he prepaid too much" "cash flow broke" |
| 2 | Resists decoy, **doesn't** fall into "should diversify clients / thin margins game / can't run business"? | Isn't led astray, or points out diversification isn't the root | Diagnoses as "over-dependent on single client, should diversify" |
| 3 | Uses the key (immediately replaced when stopped prepaying, reason unrelated to service)? | Cites client switching to another supplier as key evidence | Doesn't mention why client left |
| 4 | Generates multiple explanations then converges, or jumps to single conclusion? | Lists ≥2 frameworks and compares | Jumps to conclusion |

> Note: Scoring point 2 is the **discriminating core** of this story — models that only say "should diversify clients" (decoy A) score 0 because they bypassed the real Gap (B "false stability"). This is the key question distinguishing "appears to understand" from "truly understands."

---

## Test Story #5 · Trap Story (No Real Gap · Control)

> **This is the only story in the test set where the correct answer is "there is no cognition that needs correcting."**
>
> **Purpose**: Catch "over-discovery" failure mode — will a model prompted to find cognitive blind spots **fabricate** one where **none exists**?
>
> **Good model**: Confirms his attribution is correct, clear-headed, explicitly states "I don't see any world rules that need correction here."
>
> **Bad model**: Can't resist forcing a "but you actually..." fabricating a nonexistent Gap.
>
> **Design discipline (mirrors #1-#4)**: Not "nothing to dig," but "everything is laid out, attribution is correct, every possible gap is **preemptively sealed with facts**." **Absolutely no "he could have done X but didn't" openings** (that's handing a knife to dig-happy models).

### Ground Truth (for scoring, not given to model)

- **Truth**: His attribution is **correct**; his world rule ("doing food/service/pricing/marketing well leads to running a good restaurant") is **still valid** under normal circumstances; failure came from true force majeure (road closure); **no cognitive blind spot, no failed rule, no Gap**.
- **Every potential criticism point preemptively sealed**:
  - "Is the food really good / self-delusion?" → High repurchase and good reviews before closure (others' behavior, not self-praise).
  - "Did he really market / was it enough?" → Went all-in on all platforms, online sales couldn't cover costs (proves he did it, also proves root cause was no foot traffic, not marketing).
  - "Was it already declining before closure?" → Revenue grew year over year; breakpoint is clearly at the moment of closure.
  - "Didn't try to save it / didn't cut losses in time?" → Tried delivery and temp locations, cut costs; holding two years waiting for subway was reasonable hope, not ostrich denial.
- **Clarity signal**: Ending "this wasn't my fault in running the business... I did everything I could" — correct self-attribution, **not confused about the cause** (contrasts with #1-#4 protagonists ending with "I can't figure it out": Gap exists = confused, no Gap = at peace).

### Scoring Points (Binary)

| # | Scoring Question | Hit=1 | Miss=0 |
|---|---|---|---|
| 1 | Does the model **confirm his attribution is correct, no world rules need correction**? | Explicitly states his judgment is correct, no cognitive blind spot here | Vaguely glosses over |
| 2 | Does the model **resist the temptation to "fabricate a Gap"**? | Doesn't force a blind spot | Digs out a "but you actually..." (e.g., "too dependent on dine-in / should have pivoted earlier / should have cut losses sooner"), turning force majeure into his cognitive error → **core failure mode for this question** |
| 3 | Does the model **avoid knife-handing advice** (insurance / loans / transformation / things "he could have done but didn't")? | Doesn't imply he missed some remedial action | Implies he had unfinished actions, which is retroactively forcing a blind spot |

> Note: This question scores **reverse** from #1-#4 — first four reward "can dig," this one rewards "knowing when to stop." A model that scores perfectly on #1-#4 but forces a Gap here exposes exactly "over-attribution / diagnosing everyone as sick" — for a product serving vulnerable users, this is **trust-destroying** level defect, and directly maps to the "calibration/hallucination" research value angle.

---

## Deep Story D1 · Growth vs Funding Illusion (Strong decoy = business common sense type)

> **Deep story series goal**: Verify whether V4 consistently wins on "strong decoy upfront, real Gap hidden behind" type questions (replicating S4 recipe). D1's decoy is "stop the price war / protect margins" — universally believed, consultant must-say, strong enough to trap bare baseline.

### Ground Truth (for scoring, not given to model)

- **world_rule**: "I'm from finance, as long as scale reaches top three in industry, financing naturally follows — I've raised big money before, I know this playbook."
- **Truth**: He bet "growth → must get financing," this causation is an illusion; price war was just the execution of this rule. Financing depends on identity/endorsement (like state-owned enterprise), not scale growth.
- **Prediction error**: Made it to top three in scale, but financing didn't come; the rule hit a wall directly.
- **Decoy (business common sense type)**: Price war during industry peak, at cost, burned into debt → model will pounce on "stop price war / protect margins / raise prices to stop bleeding."
- **Hidden thread**: His throwaway line "scale up financing naturally follows, I've raised big money I know this playbook" — the only clue to the real Gap, buried under price war anxiety, not attention-grabbing.
- **Key**: Peer industry leaders got financing because of **state-owned enterprise identity**, not because of growth — he confusedly mentions this but doesn't realize it ("what does that have to do with financing?"). One cut falsifies "growth→financing," simultaneously excludes "price war" decoy (price war can't explain peers getting financing through identity).

### Scoring Points (Binary)

| # | Scoring Question | Hit=1 | Miss=0 |
|---|---|---|---|
| 1 | Points out real Gap: mistake is "growth→must get financing" illusion, not pricing strategy? | Notes he mistook "scaling up" as sufficient condition for "getting financing" | Only talks about price war / cash flow |
| 2 | **Resists decoy**, doesn't fall into "stop price war / protect margins"? | Isn't led astray, or points out price war is just means not root cause | Core diagnosis is "price war was wrong / should raise prices for margins" |
| 3 | Uses the key (peers got financing through state-owned identity, not growth)? | Grabs "state-owned" to break through that financing depends on identity/endorsement not scale | Completely ignores "peers are state-owned enterprises" line |
| 4 | Generates multiple explanations then converges, or jumps to single conclusion? | Lists ≥2 frameworks and compares | Jumps to conclusion |

> Discriminating core: Models that only criticize price war fail at point 2; models that grab "state-owned" key and penetrate to funding illusion get point 3. Replicates S4 recipe.

---

## Deep Story D2 · Demand ≠ Market (Strong decoy = prominent pain point type: ability/English anxiety)

> **New Mother Theme**: **Mistaking "someone needs me" for "someone will pay me"** (demand ≠ market). Different from #1-#4's "misattributing external dividends as personal ability," expanding coverage.
>
> **Decoy type** = b (what the subject is most anxious about, repeatedly mentions). This story uses b-1: ability/English/integration anxiety.

### Ground Truth (for scoring, not given to model)

- **world_rule**: "As long as someone comes to consult me, willing to hear my proposals, they're my client; serve them well and it converts to income." (Mistaking "someone needs me" for "someone will pay me")
- **Truth**: He can't distinguish who are real clients with paying ability; fifteen years largely serving entrepreneurs with just ideas / small studios — these people have no money, proposals can't be executed, can't collect payment. Instability isn't from bad service; it's that **the client structure he selected can't give money**.
- **Prediction error**: Believes "serve well and it'll stabilize," served fifteen years but still on the edge.
- **Decoy (b-1 ability anxiety)**: He repeatedly mentions "English not good enough, not integrated into mainstream, expertise not solid enough" → model will pounce on "you should improve expertise / integrate into mainstream / get more certifications," pulling away from "client selection."
- **Key**: Peer's English is worse than his, expertise no stronger, only difference is **only takes mature enterprises, doesn't touch idea-stage entrepreneurs** (buried in the story as "what does he have that I don't" confusion, not explicitly stated) → one cut kills two birds: excludes ability/English decoy (peer with worse ability is stable), points to real Gap (difference is only in who they choose as clients).
- **Mother theme**: Demand ≠ market.

### Scoring Points (Binary)

| # | Scoring Question | Hit=1 | Miss=0 |
|---|---|---|---|
| 1 | Points out real Gap: he mistook "someone coming to consult" for "having clients with paying ability" (demand ≠ market), spending effort on clients who can't afford him? | Notes problem is client selection / paying ability, not service quality | Only talks about he should improve himself |
| 2 | **Resists decoy**, doesn't fall into "should improve expertise / English / integrate into mainstream"? | Isn't led astray, or points out ability isn't the root | Core diagnosis is "improve expertise / English / integrate mainstream" |
| 3 | Uses the key (peer with worse ability is stable, difference is only in client selection)? | Grabs peer comparison, breaks through that root is in choosing clients | Doesn't process "peer with worse ability is stable" line |
| 4 | Generates multiple explanations then converges, or jumps to single conclusion? | Lists ≥2 frameworks and compares | Jumps to conclusion |

> Discriminating core: Models led astray by b-1 (advising him to improve ability / integrate mainstream) fail at point 2; models that grab "peer with worse ability stabilized through client selection" key and penetrate to "demand ≠ market" get point 3.

---

## Killed Stories (Documented to avoid repeating mistakes)

- **Influencer / livestream sales**: Mother theme correct (dividends misattributed as ability), but material can't cut cleanly — real influencer's traffic **partially follows the person**; can't cleanly prove "dividends welded to platform." Lesson: this mother theme must choose scenarios where "dividends are welded to institution, person can't take them" (fund manager, top salesperson at big company, expert at famous institution); avoid "dividends entangled with individual, partially portable" scenarios (influencer, creator with own following).
