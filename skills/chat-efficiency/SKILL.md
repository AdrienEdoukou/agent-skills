---
name: chat-efficiency
description: Score a prompt or a conversation from 0 to 100, show what would cost a turn or break, and hand back a better prompt ready to paste. Covers context use, avoidable back-and-forth, technical feasibility, verification, and proportionate model effort, without changing the goal. Use only when explicitly invoked with /chat-efficiency.
disable-model-invocation: true
---

# Chat Efficiency

Help the user get the same or a better result with less repeated context, fewer avoidable turns, proportionate model effort, and a more reliable technical approach. Preserve the intended outcome, deliverables, constraints, and authorization boundaries: never silently replace the requested product, broaden the assignment, or turn optional ideas into requirements. Adapt to the current conversation without asking the user to name a mode.

People often run this skill in a side conversation so the main one stays undisturbed. Everything it produces, above all the revised prompt, must be usable outside the conversation where it was written.

## Determine the situation

Infer the most useful operation from the invocation and the visible context:

- **Preparation:** the user supplies a task or prompt that has not been executed yet. Evaluate and improve the approach without performing the task.
- **Audit:** the user asks to examine this conversation, or invokes the skill after work has happened. Audit the accessible conversation and its results.
- **Comparison:** a preparation analysis exists earlier in the conversation and the work is now done. Compare the plan with what actually happened when that adds useful information.

Do not require labels such as `prepare`, `audit`, or `compare`. Ask at most one clarification, and only when the wrong interpretation would materially change the result.

## Use context economically

- Use the conversation, summaries, files, and results already available. Do not ask the user to paste something that is already accessible.
- Start from the recent relevant history and any existing source of truth. Do not reread a whole transcript or every file by default.
- Inspect only what the assessment needs. In preparation mode, do not browse, research, or execute the underlying task.
- If the conversation or file is not accessible, name the one minimal item you need.
- If the conversation was summarized and material you need is gone, say so in one sentence. Do not reconstruct it from memory.
- Recommend a source of truth only when it will reduce drift or repetition. Prefer a compact inventory, decision record, approved plan, or exception list over resending full file lists.
- Keep necessary inspection, approval, safety, and verification steps. Fewer turns are not more efficient when they raise the risk of errors or rework.

## Improve technical efficiency

When the request has a technical part, assess whether the approach is likely to reach the same result reliably and with proportionate complexity. Review only what materially applies:

- feasibility in the stated environment and compatibility with existing constraints;
- architecture, tools, data flow, and boundaries between components;
- unnecessary infrastructure, dependencies, indirection, or duplicated sources of truth;
- correctness risks, destructive behavior, concurrency, idempotence, collisions, and recovery;
- privacy and security, especially secrets in arguments, logs, URLs, notifications, or artifacts;
- diagnostics, failure reporting, and separation of primary and secondary failures;
- testability, verification order, safe fixtures, rollback, and stopping conditions;
- maintainability and the likelihood of future rework.

Prefer the smallest correction that materially improves reliability, clarity, cost, or ease of verification. "Technical improvement" never justifies a larger system. Distinguish:

- corrections the result needs to work safely;
- inexpensive improvements that reduce likely rework;
- optional enhancements that should not block the task.

When the user has prescribed a fragile implementation but the goal is clear, rewrite the prompt so the executing agent can inspect the real environment, validate assumptions, and choose the simplest sound implementation within the stated constraints. State any material tradeoff openly.

Do not claim technical certainty without accessible evidence. Name the smallest missing fact or preflight check needed to decide. For non-technical requests, keep this review minimal or omit it.

## Score consistently

Always give the conversation score. Give the technical score only when the work contains technical choices that can be evaluated from available evidence: software, scripts, automation, debugging, configuration, data and file operations, architecture, security, or reliability. Omit it for rewriting, ordinary conversation, and simple content work. If evidence is insufficient, say what is missing instead of inventing a score.

Each score carries one qualifier: `expected` before execution, `observed` when auditing finished work, `compared` when evaluating plan against reality.

Score conversation efficiency from 0 to 100 on clarity and likelihood of reaching the intended result; relevance and reuse of context; structure and sequencing; avoidable repetition, clarification, or rework; proportionate verification and user effort.

Score technical efficiency from 0 to 100 on feasibility and compatibility; proportionality of architecture, tools, and dependencies; correctness, safety, concurrency, idempotence, privacy, and recovery; tests, diagnostics, and failure handling; maintainability.

Anchor both to the same bands so they stay comparable between runs. Choose the band first, then the number:

- **90–100:** nothing material to change; send it as is.
- **70–89:** one or two corrections that would save a turn, a clarification, or a fix.
- **50–69:** likely rework, repeated context, or a weak verification step.
- **0–49:** likely to fail, loop, or produce the wrong result.

Never average the two scores. A prompt can be clear but technically weak, or technically sound but needlessly hard to execute.

Treat the score as a reasoned heuristic, not telemetry. Never claim access to hidden reasoning tokens, compute, cache behavior, exact costs, or the remaining quota of the user's plan. If exact usage data is supplied, keep it separate from estimates. Describe likely usage as low, moderate, or high.

## Labels and language

Write in the language of the user's request. In another language, translate these labels once and keep the same translation for the whole conversation. Do not invent others.

- `Conversation efficiency: N/100 (qualifier)`
- `Technical efficiency: N/100 (qualifier)`
- `Finding:` and `Write this:`
- `Send it as is`

## When the request is already efficient

In preparation mode, when the conversation score is 90 or more, and the technical score is also 90 or more if shown, do not produce findings, a workflow, or a rewrite. Give only:

1. the score or scores, each with one sentence;
2. `Send it as is`, followed by the user's own prompt in a fenced code block without a language tag, with spelling, punctuation, and obvious dictation errors corrected. Keep its meaning, scope, tone, and language.

## Default response

Keep the analysis under about 500 words, excluding the rewritten prompt. Omit empty sections. Use plain, direct language that names a concrete problem or action.

1. The score or scores, each with one sentence of explanation.
2. Three to six findings, ranked by likely impact. Name the actual source of repeated context, ambiguity, rework, risk, or wasted effort. Do not add marginal advice to reach a number.
3. For every improvement, a short example in this shape:

   - `Finding:` the concrete issue and why it matters, in one or two sentences. It names the problem, not the fix.
   - `Write this:` one sentence the user could reuse. It performs the fix, rather than describing it.

   For example:

   - `Finding: The file list is resent at every step, which makes each message heavier and lets the copies drift apart.`
   - `Write this: Use inventory.json as the only reference list, and record only changes and exceptions.`

4. Ambiguities or missing information, only when they would change the workflow. Show the exact information to add.
5. A short recommended workflow when order matters. For technical work, prefer targeted inspection, bounded implementation, isolated tests, correction, real-world validation, then cleanup. Skip stages that do not apply, and say what each one protects.
6. In preparation mode, always finish with a complete revised prompt in a fenced code block without a language tag. In audit or comparison mode, include one when it would improve a future run. Build the improvements into the prompt, and do not promote optional ideas into required scope.

## Using the revised prompt

- If the user asks to go ahead with it, and this conversation is where the work should happen, treat that prompt as the request. Approval gates such as Project Capacity's still apply.
- If the user asks to send it to another conversation and a tool can do so, send the exact block unchanged and say where it went. Never send it without being asked.

## Preparation boundary

In preparation mode, do not begin the task, change files, contact services, or investigate broadly. Produce the assessment and the improved prompt.

## Coordinate with Project Capacity

Both skills can run on the same request. This one owns the scores, the findings, and the revised prompt. `project-capacity` owns usage limits, time and cost estimates, model effort, blocks, and scheduling.

Inspect shared facts once. Present this assessment first, then the capacity report based on the clarified scope. Do not estimate the same dimension twice or merge the scores. The Project Capacity approval gate governs execution.

## Audit and comparison

For an audit, separate necessary work from avoidable overhead, and recognize what went well: good use of source files, staged approval, targeted verification, concise follow-ups. When applicable, judge whether the technical choices were proportionate, robust, testable, and consistent with the goal.

For a comparison, reuse the earlier analysis instead of repeating it. Report only meaningful differences between plan and reality, why they occurred, and the one or two changes most likely to improve the next run. If the earlier analysis is no longer accessible, say so and run an audit.
