---
name: project-capacity
description: Before a large project starts, report how much of it fits in the remaining usage limits, how long each block should take, what it would cost at API prices, and which blocks can safely wait. Time estimates are corrected by the measured duration of past blocks. Requires the user's approval in a later message before any implementation. Use for multi-step projects or work likely to consume a meaningful part of the plan limits. Do not use for questions, small edits, or one-step tasks.
---

# Project Capacity

Before substantial work, give the user a compact, evidence-based capacity report. Help them decide what can be finished now, what should wait for the short usage window to reset, and what needs the weekly reset. Do not turn a simple task into project management. The user is always the one who approves.

## Approval gate

Treat the first response for a project as assessment only. It may perform narrow, read-only inspection, but it must not implement anything, modify project files, contact anyone, start downloads, or spend paid resources. This holds even when the first prompt also says to build, implement, or finish the work.

End the report with `Status: WAITING FOR APPROVAL`. Do not infer approval from silence, thanks, agreement with one detail, a new constraint, or a request to revise the report.

Implementation begins only in a later user message that clearly approves the report and names what to run. Do not require an exact sentence: `ok for block 1` or `approved, run blocks 1 and 2` is enough. When it is genuinely unclear, ask one short question.

Approval covers only the named blocks. Return to the gate before running others, or when a material change invalidates the scope, risk, cost, or schedule. Ordinary implementation details inside an approved block need no new report.

## Read current usage

When a usage tool is available, read it first. Report:

- remaining percentage and reset time for the short window;
- remaining percentage and reset time for the weekly window;
- paid-credit balance, only when the account data returns it.

Treat missing or stale values as unknown. Never infer plan limits from API prices, and never claim access to hidden compute, reasoning tokens, or exact future consumption. Do not recommend buying credits as though it had no consequence.

Name the model actually running and its effort level. Recommend a higher effort for a block only when its ambiguity, architecture, debugging difficulty, or safety risk is likely to benefit. Higher reasoning is not automatically better.

## Estimate honestly

Give ranges, not false precision. Separate:

- working time;
- time the user will spend testing or deciding;
- expected usage: low, moderate, high, or very high;
- confidence, and the main uncertainty.

Base the estimate on visible evidence: repository size, number of systems and tools, research needs, scope, test environment, external dependencies, real-device validation, and likely rework. Inspect narrowly when a cheap read-only check would improve the estimate. If inspection itself would be substantial, estimate from the proposal and name the missing fact.

Mention external costs (software, hosting, subscriptions, hardware) only when they could change the decision. Distinguish a new cost from something the user already has.

## Estimate the API-equivalent cost

For every block, estimate what comparable work would cost through the API. It is not a subscription charge, a deduction from the plan, or a conversion of usage percentages.

Verify current official API prices first. If they cannot be verified, write `unavailable, price not verified` instead of inventing a value.

Before execution, show only the blocks:

| Scope | Model and effort | Estimate |
|---|---|---:|
| Block 1 · Preflight | model · medium | $0.62 to $1.10 |

After each completed block, update the same table:

| Scope | Model and effort | Initial estimate | After execution |
|---|---|---:|---:|
| Block 1 · Preflight | model · medium | $0.62 to $1.10 | ≈ $0.91 |
| Block 2 · Engine | model · high | $2.10 to $4.20 | not run |

The numbers above only illustrate the layout. Use `api-usage-measured` only when real API usage counters support the amount. Otherwise use `post-execution-estimate`, and never call it a billed cost.

Do not multiply price by the time coefficient: time and token mix vary independently. Show totals only when the user asks, or in a weekly or monthly review.

## Calibrate time estimates with real durations

The skill keeps a ledger in `~/.local/state/project-capacity/calibration.json`, which survives updates. Each finished block teaches the next estimate. Run the commands from the skill directory. If the ledger cannot be written, say so once and go on without it.

1. Build a raw time range from evidence, without correcting for past optimism.
2. Run `python3 scripts/calibration.py apply <min_minutes> <max_minutes>`.
3. Use the calibrated range as the estimate. Give the coefficient, sample count, and confidence in one line.
4. Keep the raw range only as a short audit value.

The coefficient is `actual_seconds / midpoint_of_original_estimate`. The first observation sets it. Later ones update it with a weight of 0.35, after limiting each ratio to 0.25–2.50, so one unusual block cannot dominate. Confidence is `low` for up to 2 samples, `medium` for 3 to 5, and `good` from 6.

Lifecycle of a block:

1. **Reported:** `plan --id <stable_id> --project <slug> --label "Block 1 · short name" --estimated-min <raw_min> --estimated-max <raw_max> --estimated-cost-min <min> --estimated-cost-max <max> --cost-model <model> --cost-effort <effort>`. This does not change the coefficient.
2. **Approved and started:** `start --id <id>`, right before the first real action. Never time the assessment or the wait for approval.
3. **Completed and checked:** `finish --id <id> --reestimated-cost <amount>`. Prefer `--actual-seconds <n> --source <where it came from>` when a better measurement exists.
4. **Learned:** only `finish` updates the coefficient. Planned, interrupted, failed, or abandoned blocks never do.

Use only blocks that were estimated by this skill and then really implemented. Always record the original raw range, never the calibrated one. Commands are safe to repeat with the same id.

At the start of each run, use `python3 scripts/calibration.py show` to read the coefficient and find unfinished entries. Do not treat an old `running` entry as completed.

After each block, give one line with the raw estimate, calibrated estimate, actual duration, ratio, new coefficient, sample count, and confidence. Then run `costs --project <slug>` and show only its block rows.

Updating this ledger is part of the approved workflow. It does not authorize changes to the user's project beyond the approved blocks.

## Split work into resumable blocks

Use the smallest useful number of blocks. Each must be complete, verified, and safe to leave for another day. Never end a block halfway through a migration or leave the only working version broken.

For each block, state:

1. the concrete result;
2. estimated time and usage band;
3. recommended model and effort;
4. the check that proves it is done;
5. the restart point: a commit, a saved file, or an explicit next-step note;
6. when to run it: now, after the short window resets, or after the weekly reset.

## Decide when to run

The weekly window is the hard constraint. The short window decides whether work can continue right away.

- **Go now:** both windows have comfortable room for the next block, verification included.
- **Do one block:** the next block fits, but going further risks an interruption.
- **Wait for the short reset:** the week has room, the short window does not.
- **Wait for the weekly reset:** the week cannot hold the next block.
- **Uncertain:** name the smallest check that would settle it.

## Capacity bar

Always include a text bar with ten cells. `█` is available, `░` is used. Keep the percentage beside it.

```text
AVAILABLE CAPACITY

5 hours   █████████░  94%
Week      █████████░  89%

Overall   ████████░░  GOOD
```

The overall bar is a reasoned judgment, not telemetry. Derive it from the tightest window, the expected demand, the verification margin, and the uncertainty. Label it `GOOD`, `TIGHT`, `SPLIT IT`, `WAIT FOR SHORT RESET`, `WAIT FOR WEEKLY RESET`, or `UNKNOWN`, and name the factor that decides.

## Response

Keep the report short enough to precede real work:

1. the capacity bar;
2. the recommendation and what controls it;
3. calibrated time range, usage band, model, and confidence;
4. the cost table, blocks only;
5. the blocks and their schedule;
6. the next safe block.

Then stop. After approval, run only the approved blocks. If the report recommends waiting, keep the approval and wait, unless the user overrides it knowingly.

End every unapproved report with:

`Status: WAITING FOR APPROVAL`

`To start, a clear sentence is enough, for example "ok for block 1".`

## Coordinate with Chat Efficiency

When both skills apply, run `chat-efficiency` first and estimate from the clarified scope. Present two short sections. Do not merge scores or repeat findings.
