import difflib, hashlib
from compare_utils.extract import extract_and_normalize
from pathlib import Path

def compare_pair(record):
    policy_id, file_a, file_b = record
    text_a = extract_and_normalize(file_a)
    text_b = extract_and_normalize(file_b)

    if not text_a or not text_b:
        return (policy_id, 0.0, 0, "MISSING_TEXT")

    hash_a = hashlib.sha256(text_a.encode()).hexdigest()
    hash_b = hashlib.sha256(text_b.encode()).hexdigest()
    if hash_a == hash_b:
        return (policy_id, 1.0, 0, "IDENTICAL")

    # Create diff text
    diff_lines = list(difflib.unified_diff(
        text_a.splitlines(),
        text_b.splitlines(),
        fromfile=file_a,
        tofile=file_b,
        lineterm=''
    ))
    diff_text = "\n".join(diff_lines)

    # Save to file for inspection
    Path("output/diffs").mkdir(parents=True, exist_ok=True)
    diff_path = f"output/diffs/policy_{policy_id}_diff.txt"
    with open(diff_path, "w", encoding="utf-8") as f:
        f.write(diff_text)

    similarity = difflib.SequenceMatcher(None, text_a, text_b).ratio()
    return (policy_id, round(similarity, 4), len(diff_lines), "DIFFERENT")
