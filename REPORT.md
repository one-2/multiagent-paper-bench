# Report: multi-agent paper classifier

The classifier is not precise enough for use without a check. **Its precision on the corpus is much lower than its test precision.**

- Test precision: 0.791 (n=50, 10 positives, mean of 3 runs, range 0.769 to 0.833).
- Audit precision on the corpus: 0.28 (14/50, 95% Wilson interval 0.175 to 0.417).

The predicted positives in [`predictions/positives.jsonl`](predictions/positives.jsonl) are unverified candidates, not a classified set.

All labels in this report are Claude Opus labels, not human gold. "Precision" and "recall" mean agreement with these labels. Numbers are measured unless marked **inferred**.

## Audit (main quality number)

The classifier labels 35,759 papers and predicts 1,022 positives. The audit draws 50 predicted positives and 50 predicted negatives at random. The draw excludes the benchmark papers and the example papers in `LABELS.md`. Two Claude Opus agents label each paper blind. A third agent decides disagreements.

| Measure | Value | 95% Wilson interval |
| --- | --- | --- |
| Precision (predicted positives labelled yes) | 14/50 = 0.28 | 0.175 to 0.417 |
| Missed (predicted negatives labelled yes) | 1/50 = 0.02 | 0.004 to 0.105 |
| Precision, yes only if both labellers say yes | 12/50 = 0.24 | not computed |
| Precision, yes if one labeller says yes | 15/50 = 0.30 | not computed |
| Catalogue accuracy on true positives | 11/14 = 0.79 | not computed |

Estimated recall is very uncertain (**inferred**). The point estimate is 0.29: about 286 true positives among the predicted positives, and about 695 positives among the 34,737 predicted negatives. The 695 comes from 1 paper. The range is 0.07 to 0.70. This range covers only the uncertainty of the miss rate.

### Audit by stratum

Each paper has one stratum, from its title and abstract: `a` contains "multi-agent" or "multiagent"; `b` is not `a` and has another interaction word (see `README.md`); `c` is all other papers.

| Stratum | Corpus papers | Predicted positives | Audit precision | Audit missed |
| --- | --- | --- | --- | --- |
| `a` | 1,338 | 272 | 5/8 | 1/2 |
| `b` | 365 | 78 | 2/4 | 0/2 |
| `c` | 34,056 | 672 | 7/38 = 0.18 | 0/46 |
| all | 35,759 | 1,022 | 14/50 | 1/50 |

The counts for `a` and `b` are too small to compare strata with confidence.

### False positives (36 of 50 audited positives)

One reader of the labeller reasons assigns each false positive to one type. The assignment is a judgement.

| Type | Count |
| --- | --- |
| Safety, security or reliability of one agent or one model. No second agent interacts. | 18 |
| No agent built on a foundation model (for example reinforcement learning, federated learning, power grid, transaction detector). | 6 |
| A second model or agent is only a tool: defender, auditor, supervisor, consulted model or teacher model. | 5 |
| The other party is a human or a simulated user. | 3 |
| Several LLM agents, but no interaction risk and no interaction. | 2 |
| Software systems engineering (static analysis, runtime state). | 2 |

The classifier gives `evals` to 24 of the 36 false positives and `control` to 8. The other 4 have 1 each in `taxonomies`, `training`, `modelorgs` and `environments`. **Inferred:** the model reads words such as "agent", "attack" and "risk" as a risk between agents, when only one agent is present.

## Why test precision differs from audit precision (inferred)

Test precision is 0.791 (mean of 3 runs, n=50). Audit precision is 0.28 (n=50).

- The test sample has 30 papers from `a`, 14 from `b` and 6 from `c`.
- In the corpus, 672 of the 1,022 predicted positives (66%) are in `c`. Audit precision there is 7/38.
- The test precision weighted to the corpus is 0.064 (range 0.063 to 0.064). It already shows this problem, but with only 6 test papers in `c` it cannot measure the size.

A new test of this explanation needs more labelled papers from stratum `c` among the predicted positives.

## Test set (n=50, 10 positives, 3 runs)

In the run rows of this table and of the train table, the precision, recall and F1 cells show the value and the 95% interval. Precision and recall use Wilson intervals. F1 uses a bootstrap interval. The weighted precision and catalogue accuracy cells show the value only, with no interval.

| Run | tp/fp/fn | Precision | Recall | F1 | Weighted precision | Catalogue accuracy |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 10/2/0 | 0.833 (0.552 to 0.953) | 1.000 (0.722 to 1.000) | 0.909 (0.769 to 1.000) | 0.064 | 0.700 |
| 2 | 10/3/0 | 0.769 (0.497 to 0.918) | 1.000 (0.722 to 1.000) | 0.870 (0.700 to 1.000) | 0.063 | 0.800 |
| 3 | 10/3/0 | 0.769 (0.497 to 0.918) | 1.000 (0.722 to 1.000) | 0.870 (0.700 to 1.000) | 0.063 | 0.800 |
| Mean (range) | | 0.791 (0.769 to 0.833) | 1.000 (1.000 to 1.000) | 0.883 (0.870 to 0.909) | 0.064 (0.063 to 0.064) | 0.767 (0.700 to 0.800) |

The target is 0.85 or more for precision, recall and F1. **Precision misses the target** in all 3 runs. Recall and mean F1 meet it. Mean catalogue accuracy meets its aim of 0.75. The `include` value differs between runs for 2 of 50 papers.

## Train set (n=50, 4 positives, 3 runs)

| Run | tp/fp/fn | Precision | Recall | F1 | Weighted precision | Catalogue accuracy |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 4/0/0 | 1.000 (0.510 to 1.000) | 1.000 (0.510 to 1.000) | 1.000 (1.000 to 1.000) | 1.000 | 1.000 |
| 2 | 4/2/0 | 0.667 (0.300 to 0.903) | 1.000 (0.510 to 1.000) | 0.800 (0.333 to 1.000) | 0.503 | 1.000 |
| 3 | 4/1/0 | 0.800 (0.376 to 0.964) | 1.000 (0.510 to 1.000) | 0.889 (0.500 to 1.000) | 0.992 | 1.000 |
| Mean (range) | | 0.822 (0.667 to 1.000) | 1.000 (1.000 to 1.000) | 0.896 (0.800 to 1.000) | 0.832 (0.503 to 1.000) | 1.000 (1.000 to 1.000) |

**Train is a fit to 4 positives.** The final rubric adds rules that come from a reading of the train errors of the version before it. Mean train precision also misses the target. The `include` value differs between runs for 3 of 50 papers. These 3 runs are a repeat made for this report, after the rubric was fixed.

## Keyword baseline

The baseline says yes when the title or abstract contains "multi-agent" or "multiagent". It gives the same result in each run.

| Set | Precision (95% Wilson) | Recall (95% Wilson) | F1 |
| --- | --- | --- | --- |
| test, n=50 | 7/30 = 0.233 (0.118 to 0.409) | 7/10 = 0.700 (0.397 to 0.892) | 0.350 |
| train, n=50 | 1/30 = 0.033 (0.006 to 0.167) | 1/4 = 0.250 (0.046 to 0.699) | 0.059 |
| known positives, n=57 | not defined | 30/57 = 0.526 | not defined |

## Known-positive recall

The source is a hand-curated catalogue list with 73 arXiv links. 72 of them have a label. A Claude Opus agent labels 57 of the 72 as positive. Each has a single label, from the abstract only.

| Run | Recall |
| --- | --- |
| 1 | 54/57 = 0.947 |
| 2 | 53/57 = 0.930 |
| 3 | 55/57 = 0.965 |
| Mean (range) | 0.947 (0.930 to 0.965) |

15 of the 57 positive labels have low confidence. This recall is for a hand-picked list. **Inferred:** it is not the recall on the corpus.

## Labeller agreement

Two independent Claude Opus labellers, before the third agent decides.

| Set | n | `include` agreement | Cohen's kappa | `catalogue` agreement (both say yes) |
| --- | --- | --- | --- | --- |
| Benchmark | 100 | 97/100 | 0.879 | 10/13 (kappa 0.629) |
| Audit | 100 | 97/100 | 0.879 | 13/13 |

Agreement between two agents of one model does not show that the labels are correct.

## Model, thinking and wall time

The classifier is `nvidia/Qwen3.6-35B-A3B-NVFP4` on a local GPU server. The rubric blob sha is `216e7853e0b11e2c66d607d02be755ed523fac5a`. Thinking is off.

The thinking comparison uses the first rubric version on train, one run for each setting, n=50.

| Thinking | Precision | Recall | F1 | Wall time |
| --- | --- | --- | --- | --- |
| off | 0.333 | 0.750 | 0.462 | 28.4 s |
| on (cap 2,000 tokens) | 0.375 | 0.750 | 0.500 | 1,116.4 s (1 failed attempt) |

The final rubric is not tested with thinking on.

| Cost | Value |
| --- | --- |
| Paid API | USD 0 |
| Classify, segment 1 | 2,133 papers. Duration not logged; about 11 minutes at the logged rate of 3.33 papers/s (**inferred**). Concurrency 16. |
| Classify, segment 2 | 33,626 papers in 19,049 s (5.3 h), 1.77 papers/s. Concurrency 8. |
| Failed papers | 0 |
| Test run | mean 68.0 s (67.6 to 68.6), 3 runs, with the known positives |
| Train run | mean 32.3 s (31.6 to 32.7), 3 runs |
| Claude agents | 25 (reported count, not checked for this report) |

## Predicted positives by catalogue

The corpus is 35,759 arXiv papers published from 2026-08-20 to 2026-12-17.

| Catalogue | Predicted positives |
| --- | --- |
| `evals` | 621 |
| `control` | 214 |
| `environments` | 108 |
| `taxonomies` | 39 |
| `modelorgs` | 25 |
| `incidents` | 9 |
| `training` | 6 |
| total | 1,022 |

These are counts of predictions, not of correct labels.

## Limits

- The labels are Claude labels, not human gold.
- The labels rest on arXiv abstract pages. No labeller reads full texts systematically.
- In 6 of 8 first-pass batches (150 labels), the labellers skip the web lookup. Those batches are done again with the lookup. 4 of 150 labels change (2 in `include`, 2 in `catalogue` only).
- Train has 4 positives and test has 10. The aim was 20 or more in each.
- The rubric excludes cooperation benchmarks for team tasks. This is narrower than `LABELS.md`.
- The test set is scored in one session of 3 runs.
- Audit precision is far below the target. The positives file is a candidate list, not a classified set.
- The audit has 50 papers on each side. It does not check the other 972 predicted positives.
- The rubric and the classify script are not in this repository. You cannot reproduce the predictions from this repository alone.
- Some predicted positives have a reason that denies an interaction risk, for example "not agent interaction risks". A pattern match (`not`, `rather than` or `without`, then `risk` in the same sentence) finds 79 of 1,022. It does not count other phrasings.
- Runs of the same rubric give different results.
