"""
UC-0A — Complaint Classifier
Complaint classification agent that reads a CSV row containing a citizen complaint
and outputs a structured classification with category, priority, reason, and review flag.
"""
import argparse
import csv
import os

ALLOWED_CATEGORIES = [
    "Pothole", "Flooding", "Streetlight", "Waste", "Noise",
    "Road Damage", "Heritage Damage", "Heat Hazard", "Drain Blockage", "Other"
]

SEVERITY_KEYWORDS = [
    "injury", "child", "school", "hospital", "ambulance",
    "fire", "hazard", "fell", "collapse"
]

CATEGORY_KEYWORDS = {
    "Pothole": ["pothole", "potholes", "road hole", "tyre damage", "vehicle damage"],
    "Flooding": ["flood", "flooded", "flooding", "waterlogging", "water logged", "knee-deep", "inundated"],
    "Streetlight": ["streetlight", "street light", "lights out", "lamp", "flickering", "dark at night", "no lighting"],
    "Waste": ["garbage", "waste", "trash", "overflowing bin", "dead animal", "rubbish", "dumped", "filth"],
    "Noise": ["noise", "music", "loud", "midnight", "disturbance", "barking", "honking"],
    "Road Damage": ["cracked", "sinking", "road surface", "broken road", "footpath", "tiles broken", "upturned", "manhole cover missing"],
    "Heritage Damage": ["heritage", "historic", "old city", "monument", "listed building"],
    "Heat Hazard": ["heat", "hot", "temperature", "sunstroke", "heatwave", "boiling"],
    "Drain Blockage": ["drain", "blocked drain", "sewer", "clogged", "overflowing drain", "drainage"],
}

AMBIGUOUS_PAIRS = [
    (["flood", "flooded", "drain"], "Flooding", "Drain Blockage"),
    (["pothole", "road", "cracked"], "Pothole", "Road Damage"),
    (["waste", "garbage", "blocked"], "Waste", "Drain Blockage"),
    (["streetlight", "heritage", "old city"], "Streetlight", "Heritage Damage"),
]


def _detect_category(description: str) -> tuple:
    desc_lower = description.lower()
    scores = {}
    for cat, keywords in CATEGORY_KEYWORDS.items():
        score = sum(1 for kw in keywords if kw in desc_lower)
        if score > 0:
            scores[cat] = score
    if not scores:
        return "Other", False
    best_cat = max(scores, key=scores.get)
    second_best = sorted(scores.values(), reverse=True)
    is_ambiguous = len(scores) > 1 and second_best[1] == scores[best_cat]
    return best_cat, is_ambiguous


def _detect_priority(description: str) -> str:
    desc_lower = description.lower()
    for kw in SEVERITY_KEYWORDS:
        if kw in desc_lower:
            return "Urgent"
    return "Standard"


def _generate_reason(description: str, category: str) -> str:
    desc_lower = description.lower()
    reasons = {
        "Pothole": ["pothole", "road hole", "tyre damage"],
        "Flooding": ["flood", "flooded", "water", "knee-deep"],
        "Streetlight": ["streetlight", "street light", "lights out", "dark", "flickering"],
        "Waste": ["garbage", "waste", "dead animal", "overflowing", "dumped"],
        "Noise": ["music", "noise", "midnight", "loud"],
        "Road Damage": ["cracked", "sinking", "broken", "tiles", "manhole"],
        "Heritage Damage": ["heritage", "old city", "historic"],
        "Heat Hazard": ["heat", "hot", "temperature"],
        "Drain Blockage": ["drain", "blocked", "sewer", "clogged"],
        "Other": [],
    }
    for kw in reasons.get(category, []):
        if kw in desc_lower:
            idx = desc_lower.index(kw)
            start = max(0, idx - 20)
            end = min(len(description), idx + len(kw) + 20)
            phrase = description[start:end].strip()
            return f"Complaint mentions '{phrase}'"
    words = description.split()[:8]
    return "Based on description: '" + " ".join(words) + "...'"


def classify_complaint(row: dict) -> dict:
    complaint_id = row.get("complaint_id", "UNKNOWN")
    description = row.get("description", "")
    if not description:
        return {
            "complaint_id": complaint_id,
            "category": "Other",
            "priority": "Standard",
            "reason": "No description provided",
            "flag": "NEEDS_REVIEW",
        }
    category, is_ambiguous = _detect_category(description)
    priority = _detect_priority(description)
    reason = _generate_reason(description, category)
    flag = "NEEDS_REVIEW" if is_ambiguous else ""
    return {
        "complaint_id": complaint_id,
        "category": category,
        "priority": priority,
        "reason": reason,
        "flag": flag,
    }


def batch_classify(input_path: str, output_path: str):
    results = []
    try:
        with open(input_path, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    result = classify_complaint(row)
                    results.append(result)
                except Exception as e:
                    results.append({
                        "complaint_id": row.get("complaint_id", "ERROR"),
                        "category": "Other",
                        "priority": "Standard",
                        "reason": f"Classification failed: {str(e)}",
                        "flag": "NEEDS_REVIEW",
                    })
    except Exception as e:
        print(f"Error reading input file: {e}")
        return

    try:
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["complaint_id", "category", "priority", "reason", "flag"])
            writer.writeheader()
            writer.writerows(results)
    except Exception as e:
        print(f"Error writing output file: {e}")
        return
    print(f"Classified {len(results)} complaints. Results written to {output_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="UC-0A Complaint Classifier")
    parser.add_argument("--input", required=True, help="Path to test_[city].csv")
    parser.add_argument("--output", required=True, help="Path to write results CSV")
    args = parser.parse_args()
    batch_classify(args.input, args.output)
