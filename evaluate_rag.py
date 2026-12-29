"""Prepare the manual audit and compare actual RAG predictions with A1.

Run python evaluate_rag.py --bundle after rag.py. The generated private
review bundle includes passages and predictions for manual citation checking.
No scores are invented, and unknown audit fields remain null.
"""
import argparse
import hashlib
import json
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "rag_results"
PRIVATE = ROOT / "rag_runs"
REVIEW = RESULTS / "manual_review.json"
SETTINGS = ("baseline", "improved", "focused")
ID_RE = re.compile(r"\bP[123]-[AB]-p\d{3}-c\d{3}\b")


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def citation_occurrences(explanation, sources):
    # A citation can support a sentence with several subclaims, so the
    # reviewer must inspect the full explanation as well as each occurrence.
    results = []
    for match in re.finditer(r"\[[^\[\]]+\]", explanation):
        ids = ID_RE.findall(match.group())
        if not ids:
            results.append({"citation": match.group(), "passage_id": None,
                            "source_available": False, "correct": None, "note": ""})
        for cid in ids:
            row = sources.get(cid)
            results.append({"citation": match.group(), "passage_id": cid,
                            "source_available": row is not None,
                            "source_page": row["page"] if row else None,
                            "source_section": row["section"] if row else None,
                            "correct": None, "note": ""})
    return results


def prepare():
    manifest = read(RESULTS / "manifest.json")
    corpus_id = manifest["corpus_and_code_id"]
    run = PRIVATE / corpus_id
    old = read(REVIEW) if REVIEW.exists() else {}
    result = {"corpus_and_code_id": corpus_id, "reviewer": old.get("reviewer", ""),
              "instructions": "Check the statement and citation text against the retrieved passage and original PDF. "
                              "Use true/false for correctness or null if not yet checked. "
                              "Mark evidence as full, partial, missing, or null. Do not equate retrieval success with support.",
              "experiments": {}}
    for pair in (1, 2, 3):
        gold = read(ROOT / "Gold_Labels" / f"Pair_{pair}.json")
        for setting in SETTINGS:
            stem = f"pair_{pair}_{setting}"
            pred_path = RESULTS / f"{stem}.json"
            if not pred_path.exists():
                continue
            pred = read(pred_path)
            if pred.get("corpus_and_code_id") != corpus_id:
                raise RuntimeError(f"Stale prediction: {pred_path.name}; regenerate for the current corpus.")
            evidence = read(run / f"{stem}_evidence.json")
            sources = {r["id"]: r for rows in evidence.values() for r in rows}
            digest = hashlib.sha256(pred_path.read_bytes()).hexdigest()
            previous = old.get("experiments", {}).get(stem, {})
            if previous.get("prediction_sha256") == digest and old.get("corpus_and_code_id") == corpus_id:
                result["experiments"][stem] = previous
                continue
            result["experiments"][stem] = {
                "prediction_sha256": digest,
                "type_correct": pred["conflict_type"] == gold["conflict_type"],
                "claim_correct": None,
                "claim_note": "",
                "evidence_a": None,
                "evidence_b": None,
                "evidence_note": "",
                "all_statements_cited": None,
                "citation_occurrences": citation_occurrences(pred["explanation"], sources),
                "other_notes": "",
            }
    write(REVIEW, result)
    return result


def summarize(review):
    lines = ["# Assignment 2 comparison (Gemini 3.8 Flash)", "", "Type matches use exact gold labels. Claim and citation support are assessed separately.", "",
             "| Pair | Gold type | A1 structured (Gemini) | RAG setting | RAG type | Type match | Claim match | Citations correct / checked | Gold evidence A/B |",
             "|---|---|---|---|---|---|---|---|---|"]
    def fmt(x):
        return "Yes" if x is True else "No" if x is False else "Pending"
    for pair in (1, 2, 3):
        gold = read(ROOT / "Gold_Labels" / f"Pair_{pair}.json")
        a1 = read(ROOT / "outputs" / f"pair_{pair}_Structured.json")
        a1_type = a1["conflict_type"]
        for setting in SETTINGS:
            stem = f"pair_{pair}_{setting}"
            audited = review["experiments"].get(stem)
            if audited is None:
                lines.append(f"| {pair} | {gold['conflict_type']} | {a1_type} | {setting} | Not run (retrieval-only) | N/A | N/A | N/A | See retrieval review |")
                continue
            prediction = read(RESULTS / f"{stem}.json")
            citations = audited["citation_occurrences"]
            checked = sum(c["correct"] is not None for c in citations)
            correct = sum(c["correct"] is True for c in citations)
            citation_score = f"{correct}/{checked} (of {len(citations)} occurrences)" if checked else "Pending"
            ev = f"{audited['evidence_a'] or 'Pending'}/{audited['evidence_b'] or 'Pending'}"
            lines.append(f"| {pair} | {gold['conflict_type']} | {a1_type} | {setting} | {prediction['conflict_type']} | {fmt(audited['type_correct'])} | {fmt(audited['claim_correct'])} | {citation_score} | {ev} |")
    output = RESULTS / "comparison.md"
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(output.read_text(encoding="utf-8"))


def bundle(review):
    manifest = read(RESULTS / "manifest.json")
    run = PRIVATE / manifest["corpus_and_code_id"]
    path = ROOT / "Assignment2_review_bundle.zip"
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for folder in (RESULTS, ROOT / "Gold_Labels", ROOT / "outputs"):
            for f in folder.iterdir():
                if f.is_file() and f.suffix in {".json", ".md"}:
                    z.write(f, f.relative_to(ROOT))
        for f in run.glob("*_evidence.json"):
            z.write(f, f.relative_to(ROOT))
        for f in run.glob("*_prompt.txt"):
            z.write(f, f.relative_to(ROOT))
    print(f"Private review bundle: {path.name}. Share privately for citation review, not on GitHub.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", action="store_true")
    args = parser.parse_args()
    audit = prepare()
    summarize(audit)
    if args.bundle:
        bundle(audit)
