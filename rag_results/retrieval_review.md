# Manual retrieval review

Gold labels were kept separate from the generation prompts. The judgments below compare the retrieved passages with the gold evidence after retrieval. **Full** means the main quantitative comparison is present; **partial** means a relevant claim or some of the evidence is present but the main comparison is incomplete. Sample counts and exact gold page/table locations are noted separately. The review was performed with ChatGPT assistance; the student should verify it against the PDFs.

| Pair | Setting | Paper A | Paper B | What was actually retrieved |
|---|---|---|---|---|
| 1 | Baseline (4 + 4) | Partial | Partial | A's weak correlation and equivalent predictions (P1-A-p001-c003); B discusses scope of explanations (P1-B-p008-c008), not Table 3. |
| 1 | Wider (8 + 8) | Partial | Partial | More discussion and diagnostic context, but no gold Figure 1 example or complete Table 3 comparison. |
| 1 | Focused (21 + 21) | Partial | Full | A's experimental correlation evidence, but not the Figure 1 movie-review example; B's Table 3 contains IMDb F1 0.905 / 0.863 / 0.700 (P1-B-p006-c003). |
| 2 | Baseline (4 + 4) | Partial | Partial | General improvement claim and reproducibility criticisms, rather than a NeuMF-specific comparison. |
| 2 | Wider (8 + 8) | Partial | Partial | Added evaluation context, but not the two exact gold comparisons. |
| 2 | Focused (19 + 24) | Partial | Full | A's Figure 5 and comparison context (P2-A-p006-c011, P2-A-p007-c003), but the gold 4.5% and 4.9% improvements were not in the retrieved text. B's Table 6 gives Pinterest HR@10 0.8744 vs 0.8719 and MovieLens NDCG@10 0.4470 vs 0.4369; the authors state that they reproduced NCF (P2-B-p006-c004, P2-B-p006-c005). |
| 3 | Baseline (4 + 4) | Partial | Full | Original hypothesis and study description, not Table 1 means; B reports 17 labs, 0.03 points and 95% CI [-0.11, 0.16] in the abstract (P3-B-p001-c006). |
| 3 | Wider (8 + 8) | Partial | Full | More study context; same main numerical replication result. |
| 3 | Focused (21 + 23) | Full | Full | A's Study 1 means (5.14 teeth, 4.32 lips, 4.77 hand; P3-A-p005-c001, P3-A-p005-c003), B's numerical replication result (P3-B-p001-c006). |

Pair 3 B's exact gold Figure 4 and participant count (1,894) were not retrieved; the core numerical comparison appeared in the abstract instead. Pair 3 A's gold sample size (92) was not present in the retrieved Table 1 passages. Pair 2 A's 4.5% and 4.9% appear on PDF page 6 in the edition indexed, not on page 7 with Figure 5. PDF page numbering and editions differ from printed journal/conference pages. The original Assignment 1 gold files were not edited.

The focused strategy found the core quantitative evidence in four of six papers, compared with one of six for either broad setup. This is a retrieval-level observation, not a prediction-accuracy claim. The wider and focused inputs have different lengths and the focused retrieval changes query wording and adds neighboring chunks, so their individual contributions cannot be isolated.
