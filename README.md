# SWYNEX Support Knowledge Assistant

## Project Overview
This project is a simulated customer support knowledge assistant developed as part of the SWYNEX Agentic AI Development Internship.

It classifies customer questions into three supported intents:
- Password reset
- Billing question
- Unknown request

The assistant provides approved responses, routes billing questions to support, and abstains when a verified answer is unavailable.

## Technologies Used
- Python
- Google Agent Development Kit (ADK)
- Gemini model
- JSON
- CSV

## How It Works
1. The user submits a support question.
2. The support function checks the question.
3. It identifies the matching intent.
4. It returns the approved answer or routes/abstains.
5. The validation script compares actual results with expected results.

## Validation Results
- Supplied test cases: 24
- Passed: 24
- Failed: 0
- Additional manual checks: 5
- Additional checks passed: 5

The supplied 24 records contain three unique scenarios repeated eight times. The validation file duplicates the supplied practice data, so this is a consistency check rather than an independent evaluation.

## Project Files
- `support_agent/agent.py` – Support classification logic and ADK agent.
- `support_agent/mock_input.json` – Supplied practice test data.
- `support_agent/test_agent.py` – Validation script.
- `support_agent/validation_report.csv` – Generated validation results.

## Run the Validation
From the project root, activate the virtual environment and run:

```powershell
python support_agent\test_agent.py
```

## Assumptions and Limitations
- The supplied dataset contains fictional practice examples.
- Only supplied reference answers are used.
- Unsupported questions receive an abstention response.
- No real customer records or private data are used.
- The current dataset covers only three unique scenarios.
- More varied test data is required to evaluate generalization.

## Internship Task
**Task:** Define support intents and test cases  
**Organization:** SWYNEX Technologies  
**Project Type:** Simulated Support Knowledge Assistant