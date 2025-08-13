## Pain Point to Solution Agent — Design Document

Context: Filum.ai is a Customer Experience and Customer Service Platform powered by Generative AI. This agent maps a user’s business pain point to relevant Filum.ai capabilities and returns actionable solutions. The current prototype consists of `main.py` (LLM-assisted matcher) and `features.json` (feature catalog with enriched descriptions).

Source for product terminology and alignment: https://filum.ai/en

### 1) Agent Input

Goal: capture the pain point and optional context that improves matching quality while remaining easy to provide.

- Primary format: plain text (multi-sentence supported)
- Optional tagging lines for extra context

Plain-text guidelines and examples:
- Provide the pain point in 1–3 sentences. Be specific about what’s happening and where.
- Optionally add tagged lines (any order):
  - `Industry: Retail`
  - `Channels: chat, email, Zalo`
  - `Metrics: CSAT, AHT, deflection`
  - `Stack: CRM`
  - `Constraints: compliance, tight timeline`

Example:
```
Agents are overwhelmed by repetitive delivery-status questions. It spikes on Zalo during peak hours and hurts CSAT.
Channels: chat, Zalo, email
Metrics: CSAT, AHT, deflection
```

Why this input works:
- The free-form description enables semantic reasoning.
- Optional tags (Channels/Metrics/Stack/Constraints) focus the match on relevant capabilities without requiring a strict schema.

### 2) Agent Output

Goal: present a concise, ranked set of Filum.ai solutions with a tailored explanation.

Primary format (plain text, as implemented in `main.py`):
```
Category: ...
Service: ...
Explanation: ...
```

What is included per suggestion (current prototype):
- Category and feature name for orientation in the product.
- A specific “how it helps” explanation grounded in the provided pain point.

### 3) Feature Knowledge Base Structure

In this repo, the knowledge base is `features.json`, which contains Filum.ai features with enriched descriptions. To improve matching quality in the future (without changing the current prototype), you can extend the existing schema with optional fields:

Current fields in `features.json`:
- `category`, `name`, `description`

Optional fields to add later (backward compatible):
- `problems_solved`: short phrases that mirror common pain points
- `signals`: matching keywords/synonyms to aid lexical matching
- `channels`: supported channels, e.g., `chat`, `email`, `zalo`, `call`
- `metrics_improved`: e.g., `csat`, `aht`, `deflection_rate`
- `actions`: atomic steps the feature can trigger (e.g., create ticket, send message)

These attributes are essential for robust matching because they connect user context (channels, metrics, stack) to product capabilities.

### 4) Core Logic & Matching Approach

Current prototype (LLM-assisted, implemented in `main.py`):
- Loads `features.json`.
- Builds a prompt enumerating available features.
- Uses an LLM to select top-K features and generate tailored explanations.

LLM guardrails and tips:
- Keep temperature low (0.2) for determinism.
- Make the output format explicit in the prompt.
- Keep `features.json` concise but descriptive to avoid hallucinations.

Recommended future enhancement (optional, not included here):
- Add lightweight lexical scoring before the LLM to shortlist candidates based on `signals`, `channels`, and `metrics` (if those optional fields are later added to `features.json`). Then ask the LLM to rerank/explain the top 3 candidates.

### 5) Example Pain Points → Solutions

- Pain Point: "We’re struggling to collect customer feedback consistently after a purchase."
  - Solution: Surveys (VoC) — Auto-trigger post-purchase surveys via email/SMS/Zalo; branch and throttle; low scores create tickets.
- Pain Point: "Our support agents are overwhelmed by the high volume of repetitive questions."
  - Solution: AI Inbox (AI Customer Service) — Deflect FAQs with AI Agent, retrieve answers from knowledge, route complex cases, provide 24/7 coverage.
- Pain Point: "We have no clear idea which customer touchpoints are causing the most frustration."
  - Solution: Experience (Insights) + Journeys (VoC) — Topic/sentiment analysis and journey visualization to pinpoint friction and impact.
- Pain Point: "It’s difficult to get a single view of a customer’s interaction history when they contact us."
  - Solution: Customers (Customer 360) + AI Inbox — Centralize profile, past conversations, and tickets for faster, personalized service.
- Pain Point: "Manually analyzing thousands of open-ended survey responses is too time-consuming."
  - Solution: Conversations/Surveys (VoC) + Experience (Insights) — AI topic and sentiment analysis on unstructured feedback.

### 6) Rationale and Risks

Rationale:
- Plain-text input keeps the UX simple for CLI and demos; optional tags can be parsed later if needed.
- `features.json` remains the single source of truth for the prototype, minimizing overhead.

Key risks and mitigations:
- Hallucination: restrict LLM to choose only from enumerated features.
- Overbroad suggestions: cap to top-2 or top-3 recommendations; require a tailored explanation for each.
- Ambiguous inputs: encourage providing `channels_involved` and `metrics_affected` to sharpen results.


