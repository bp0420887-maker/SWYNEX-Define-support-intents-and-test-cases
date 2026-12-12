
import json
import csv
from pathlib import Path

from agent import check_support_request

# Load the supplied test data
BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "mock_input.json"
OUTPUT_FILE = BASE_DIR / "validation_report.csv"

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    test_cases = json.load(file)

results = []

for case in test_cases:
    actual = check_support_request(case["question"])

    passed = (
        actual["intent"] == case["intent"]
        and actual["action"] == case["expected_action"]
        and actual["answer"] == case["reference_answer"]
    )

    results.append({
        "case_id": case["case_id"],
        "expected_intent": case["intent"],
        "actual_intent": actual["intent"],
        "expected_action": case["expected_action"],
        "actual_action": actual["action"],
        "expected_answer": case["reference_answer"],
        "actual_answer": actual["answer"],
        "result": "PASS" if passed else "FAIL"
    })

# Generate CSV validation report
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=results[0].keys())
    writer.writeheader()
    writer.writerows(results)

passed_count = sum(row["result"] == "PASS" for row in results)
failed_count = len(results) - passed_count

print("\nSUPPORT AGENT VALIDATION")
print("------------------------")
print(f"Total test cases : {len(results)}")
print(f"Passed           : {passed_count}")
print(f"Failed           : {failed_count}")
print(f"Report saved to  : {OUTPUT_FILE}")
