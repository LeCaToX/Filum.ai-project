import json
import os
from openai import OpenAI

# Load OpenAI API key from environment
assert os.getenv("OPENAI_API_KEY"), "Set OPENAI_API_KEY environment variable"
client = OpenAI()

# Load enriched knowledge base
with open("features.json", "r", encoding="utf-8") as f:
    features = json.load(f)

def suggest_solution(pain_point, top_k=2):
    # Prepare prompt
    features_block = "\n".join(
        [f"- {f['category']} › {f['name']}: {f['description']}" for f in features]
    )
    prompt = f"""
You are an expert in Filum.ai's platform.

A business pain point is below. Your job:
1) Select the top {top_k} most relevant Filum.ai features/services.
2) For each, output:
   - Category
   - Service
   - A **concise, tailored explanation**: show exactly *how* it addresses the pain point (do not just repeat the generic description).

Pain point:
"{pain_point}"

Available features:
{features_block}

Output plain text, one feature per paragraph, in this format:

Category: ...
Service: ...
Explanation: ...
"""

    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    return resp.choices[0].message.content.strip()

def main():
    pain_point = input("Enter your pain point: ").strip()
    print("\nSuggested Solution(s):\n")
    print(suggest_solution(pain_point))

if __name__ == "__main__":
    main()
