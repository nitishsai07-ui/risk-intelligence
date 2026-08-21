# AI-Cyber-Risk-Intelligence

AI-powered cyber threat analysis, risk segmentation, and executive reporting solution combining Python, Power BI, and AI.

---

## Project Overview
AI-powered cyber threat knowledge base and risk intelligence project built on public cybersecurity attack data.

The project combines Python-based data preparation, Power BI dashboarding, and AI-generated executive reporting to identify dominant threat patterns, target environments, and key cyber risk concentrations.

---

## Business Problem
Cybersecurity data is often highly technical and fragmented, making it difficult for decision-makers to quickly understand which attack patterns, targets, and impact types represent the most important areas of cyber risk.

---

## Business Question
Which attack patterns, target systems, and impact types represent the highest cyber risk concentration?

---

## Solution
This project transforms a public cybersecurity attack dataset into a decision-support solution consisting of:
- cleaned and normalized analytical dataset
- executive dashboard in Power BI
- AI-generated business risk summary and recommendations

---

## Key Features
- data cleaning and preprocessing in Python
- normalization of impact categories
- attack-to-target and attack-to-impact analysis
- executive KPI design in Power BI
- AI-generated cyber risk report using OpenAI

---

## Tech Stack
- Python  
- pandas  
- Power BI  
- OpenAI API  
- Markdown reporting  

---

## Project Structure
- `data/raw/` – original dataset  
- `data/processed/` – cleaned analytical dataset  
- `src/main.py` – data cleaning and transformation  
- `src/ai_report_generator.py` – AI-generated executive report  
- `reports/` – generated AI report  
- `dashboard/` – Power BI dashboard files  
- `notebooks/` – exploratory analysis  

---

## Dashboard Highlights
- Total Attack Scenarios  
- Access-Related Risks %  
- System Compromise / Execution %  
- Leading Threat Domain  
- Unique Attack Types  
- Top Risk Impacts  
- Most Frequent Attack Types  
- Most Targeted Systems  
- Leading Threat Categories

[Dashboard view](dashboard/dashboard.jpg)

---

## Key Insights
- Unauthorized access is the most frequently observed risk pattern.  
- Credential theft and account/system compromise highlight identity and access security as major control areas.  
- Windows-based environments appear most frequently among target systems.  
- The dataset shows strong concentration around access abuse, compromise scenarios, and execution-related threats.  

---

## Business Impact
The project translates complex cybersecurity data into structured, decision-ready insights.

It enables:
- identification of dominant cyber risk patterns  
- prioritization of security controls (especially identity and access management)  
- improved visibility of threat concentration across systems and environments  
- support for strategic decision-making in cybersecurity risk management  

---

## AI Layer
The project includes an AI reporting component that uses OpenAI to generate an executive-style cyber risk summary based on the processed analytical outputs.

The generated report covers:
- Executive Summary  
- Top Risk Areas  
- Recommended Actions  
- Control Priorities  
- Final Executive Note  

---

## Note
This project uses publicly available data for educational and portfolio purposes.
