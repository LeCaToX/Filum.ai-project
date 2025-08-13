# Filum.ai Pain Point → Solution Agent (Prototype)

This repo contains a minimal prototype that maps a business pain point to relevant Filum.ai features and returns concise, actionable suggestions.

Components:
- `main.py` — LLM-assisted suggester. Prompts an LLM with `features.json` and returns top recommendations.
- `features.json` — Filum.ai feature catalog with enriched descriptions.
- `DESIGN.md` — Detailed design covering input/output schemas and matching rationale.

Quick start:
1) Set your OpenAI key and run the CLI:
```bash
setx OPENAI_API_KEY "YOUR_KEY"
# open a new terminal after setting
python main.py
```
2) Enter your pain point (multi-sentence allowed), e.g.:
```
Agents are overwhelmed by repetitive delivery-status questions.
```

Tips for better results:
- Be specific about channels (e.g., chat, call, Zalo) and metrics (CSAT, AHT, deflection) in your pain point.
- 1–3 sentences recommended; multi-sentence inputs are supported. The model will produce a tailored explanation for each suggested feature.

Product terminology aligned with the Filum.ai platform overview: https://filum.ai/en


