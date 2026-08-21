import os
import pandas as pd
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("Brak OPENAI_API_KEY w pliku .env")

client = OpenAI(api_key=api_key)

# Wczytanie cleaned dataset
file_path = "data/processed/cyber_cleaned.csv"
df = pd.read_csv(file_path)

# Dodatkowe porządki bezpieczeństwa
for col in ["Category", "Attack Type", "Target Type", "Impact Clean"]:
    if col in df.columns:
        df[col] = df[col].fillna("unknown").astype(str).str.lower().str.strip()

# TOP ryzyka
top_impacts = df["Impact Clean"].value_counts().head(10)

# TOP typy ataków
top_attacks = df["Attack Type"].value_counts().head(10)

# TOP targety
top_targets = df["Target Type"].value_counts().head(10)

# TOP kategorie
top_categories = df["Category"].value_counts().head(10)

# TOP attack-target pairs
attack_target = (
    df.groupby(["Target Type", "Attack Type"])
    .size()
    .sort_values(ascending=False)
    .head(10)
)

# Budowa tekstu wejściowego do AI
prompt_content = f"""
You are a senior cyber risk consultant and executive intelligence analyst.

Based on the dataset analysis below, write a concise business-style report for senior decision-makers.

DATASET SUMMARY:
Total attack scenarios: {len(df)}

TOP RISK IMPACTS:
{top_impacts.to_string()}

TOP ATTACK TYPES:
{top_attacks.to_string()}

TOP TARGET TYPES:
{top_targets.to_string()}

TOP THREAT CATEGORIES:
{top_categories.to_string()}

TOP ATTACK-TARGET COMBINATIONS:
{attack_target.to_string()}

Please generate the output in this structure:

1. Executive Summary
2. Top Risk Areas
3. Recommended Actions
4. Control Priorities
5. Final Executive Note

Keep the tone professional, strategic, and business-oriented.
Do not describe the dataset mechanically.
Focus on risk concentration, access abuse, system compromise, and defensive priorities.
"""

response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {
            "role": "system",
            "content": "You are a senior cyber risk consultant writing for executive stakeholders."
        },
        {
            "role": "user",
            "content": prompt_content
        }
    ],
    temperature=0.4
)

report = response.choices[0].message.content

# Utworzenie folderu reports jeśli nie istnieje
os.makedirs("reports", exist_ok=True)

# Zapis raportu
output_path = "reports/cyber_executive_report.md"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(report)

print("=== RAPORT AI ===\n")
print(report)
print(f"\nRaport zapisany do pliku: {output_path}")