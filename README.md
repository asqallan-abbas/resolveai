# ResolveAI — Problem-to-Plan OS

**Tell ResolveAI the problem. Get a diagnosis, three scored solution paths, and a checklist plan you can actually finish.**

ResolveAI is a serious, premium, worldwide problem-solving product concept — not a game.
People everywhere lose time and money to the same pattern: a real problem (home, money,
work, study, tech, travel, business, habits), no clear diagnosis, too many options, and
no sequenced next step. ResolveAI turns that chaos into a plan.

## What this prototype does

Pipeline: **intake → safety guardrails → classification → root-cause diagnosis →
3 scored solution paths → recommended checklist → progress tracking → expert help when justified.**

- **Classifier** — home, money, work, study, tech, travel, business, habits (+ general),
  with visible evidence keywords and confidence.
- **Diagnosis** — primary + contributing root causes, urgency / impact / complexity (1–10).
- **Three solution paths** — Fast Fix, Balanced Plan, Expert-Led Deep Fix, each scored on
  cost, time, risk, and effort (lower is better) with a transparent value score.
- **Recommended plan** — phased checklist (Today / This week / Verify & close) with a
  measurable success criterion.
- **Progress tracker** — percent complete, next task, state.
- **Expert-help logic** — recommends a qualified professional only when complexity, impact,
  regulation, or being stuck justifies paying; free guidance first, always.
- **Guardrails** — PII redaction, prompt-injection and illegal-request blocking,
  self-harm routing to immediate human help, regulated-topic (medical/legal/financial)
  flagging with professional-advice guidance.
- **Evals** — labelled cases measuring classifier accuracy, plan completeness, and
  guardrail pass rate. Measure before claiming.

## Run it (free, Python standard library only)

```bash
python3 main.py
python3 main.py "My flight was cancelled and the hotel booking is at risk"
python3 -m unittest discover tests -v
```

No API keys, no paid services, no dependencies.

## Global vision

One trusted front door for everyday problems, in the user's language, on any phone:
speak it, photograph it, or type it — ResolveAI structures it, plans it, tracks it,
and connects a verified human expert only when that is genuinely the best path.
The moat is not the model; it is trusted diagnosis, localised verified guidance,
outcome tracking, and an expert network with measured results.

## Monetisation

| Tier | Offer | Price logic |
|---|---|---|
| **Free** | Unlimited problem intake, diagnosis, 3 paths, basic checklist | Acquisition + trust |
| **Pro** | Voice/photo intake, saved plans, reminders, progress analytics, priority templates, family/workspace sharing | Subscription (illustrative: low monthly price, localised by market) |
| **Expert marketplace** | Verified professionals for home, money, career, tech, travel, business; protected checkout, scoped briefs, reviewed outcomes | Commission on completed expert work |

Rules that protect users and the brand: free guidance first, no paywall on safety
information, transparent pricing before commitment, credentials verified, refunds for
undelivered expert work. Prices above are product logic, not revenue claims.

## Growth loop

Problem solved → outcome recorded → shareable plan/result card → new user with a similar
problem → better templates from anonymised outcome data → higher solve rate → trust and
expert supply grow. Partnerships: employers (employee problem-solving benefit), insurers,
banks, universities, and local service marketplaces.

## Roadmap

1. **Now (this prototype):** deterministic engine, evals, checklist, guardrails.
2. **Voice + photo intake:** speech-to-text (commercially licensed models), photo
   understanding for home/tech problems, multilingual UI.
3. **Governed LLM layer:** retrieval over verified, cited local guidance; LLM drafts
   plans inside guardrails; every recommendation traceable to a source.
4. **Expert marketplace:** verification, scoped briefs, protected payments, outcome reviews.
5. **Outcome intelligence:** learn which paths actually resolve which problems, by market.

## Honest positioning

Prototype built with AI assistance. The engine is deterministic heuristics over sample
templates — not a production service, not medical/legal/financial advice, and not a
substitute for qualified professionals or official sources. Verify before acting,
especially where money, safety, or deadlines are involved.

## Interview line

"I built ResolveAI, a problem-to-plan engine: it classifies a real-world problem,
diagnoses root cause, scores three solution paths on cost, time, risk and effort,
and tracks a checklist to completion — with guardrails and an eval harness, because
a helpful product must also be a safe and measurable one."
