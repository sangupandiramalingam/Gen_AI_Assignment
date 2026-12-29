# Assignment 2 comparison (Gemini 3.8 Flash)

Type matches use exact gold labels. Claim and citation support are assessed separately.

| Pair | Gold type | A1 structured (Gemini) | RAG setting | RAG type | Type match | Claim match | Citations correct / checked | Gold evidence A/B |
|---|---|---|---|---|---|---|---|---|
| 1 | definition_scope_mismatch | methodological_disagreement | baseline | definition_scope_mismatch | Yes | Pending | Pending | Pending/Pending |
| 1 | definition_scope_mismatch | methodological_disagreement | improved | definition_scope_mismatch | Yes | Pending | Pending | Pending/Pending |
| 1 | definition_scope_mismatch | methodological_disagreement | focused | Not run (retrieval-only) | N/A | N/A | N/A | See retrieval review |
| 2 | methodological_disagreement | replication_failure | baseline | contradictory_results | No | Pending | Pending | Pending/Pending |
| 2 | methodological_disagreement | replication_failure | improved | contradictory_results | No | Pending | Pending | Pending/Pending |
| 2 | methodological_disagreement | replication_failure | focused | Not run (retrieval-only) | N/A | N/A | N/A | See retrieval review |
| 3 | replication_failure | replication_failure | baseline | replication_failure | Yes | Pending | Pending | Pending/Pending |
| 3 | replication_failure | replication_failure | improved | replication_failure | Yes | Pending | Pending | Pending/Pending |
| 3 | replication_failure | replication_failure | focused | Not run (retrieval-only) | N/A | N/A | N/A | See retrieval review |
