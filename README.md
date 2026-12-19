# Multi-agent paper benchmark

100 arXiv papers labelled for one question: is the paper about risks, or test settings, that come from interaction between AI agents? Use it to measure a paper classifier.

**Warning: the precision of the local classifier on the corpus is much lower than its test precision.**

- Test precision: 0.791 (n=50, 10 positives, mean of 3 runs, range 0.769 to 0.833).
- Audit precision on the corpus: 0.28 (14/50, 95% Wilson interval 0.175 to 0.417).

The predicted positives in `predictions/positives.jsonl` are unverified candidates, not a classified set. See `REPORT.md`.

The labels are **Claude Opus labels, not human gold**. Treat agreement with them as agreement with that model. Two Claude Opus agents label each paper independently. A third Claude Opus agent decides disagreements. A human has not checked the labels.

## Files

| File | Content |
| --- | --- |
| `LABELS.md` | Label definition, catalogue values and 10 worked examples. |
| `data/train.jsonl` | 50 papers. |
| `data/test.jsonl` | 50 papers. |
| `score.py` | Scorer. Python 3, standard library only. |
| `REPORT.md` | Results of one local classifier: audit, test, train, costs and limits. |
| `predictions/positives.jsonl` | 1,022 predicted positives: `arxiv_id`, `url`, `title`, `catalogue`, `reason`, `rubric_sha`, `model`. |
| `LICENSE` | Licences. |

Each data row has: `arxiv_id`, `url`, `title`, `abstract`, `include`, `catalogue`, `stratum`, `stratum_population`.

## Sample and strata

The corpus is 35,759 arXiv papers published from 2026-08-20 to 2026-12-17. It is not all of arXiv. The sample uses a fixed seed. Each paper has one stratum. The split is set by stratum before labelling.

| Stratum | Rule (title or abstract) | Corpus papers | Train | Test |
| --- | --- | --- | --- | --- |
| `a` | contains "multi-agent" or "multiagent" | 1,338 | 30 | 30 |
| `b` | not `a`; has collusion, swarm, negotiation, society, debate, cooperation, inter-agent or "team of agents" (whole words, plurals included) | 365 | 14 | 14 |
| `c` | all other papers | 34,056 | 6 | 6 |

The sample takes many more papers from `a` and `b` than their share of the corpus. To estimate a corpus value, give each paper the weight `stratum_population` / (number of sample papers of that stratum in the file). `score.py` does this for precision.

Each split has only 6 papers from stratum `c`. One error there changes a weighted value a lot. The sample cannot measure the rate of positives in stratum `c` with precision.

## Agreement

| Field | n | Percent agreement | Cohen's kappa |
| --- | --- | --- | --- |
| `include` | 100 | 97.0% | 0.879 |
| `catalogue` (both labellers say include) | 13 | 76.9% | 0.629 |

The values compare two independent Claude Opus labellers. A third labeller decides the 6 disagreements.
Each labeller opens a web page for each paper. All final source pages are arXiv abstract pages. No labeller reads full texts systematically.

## Positive count

| Split | n | Positives |
| --- | --- | --- |
| train | 50 | 4 |
| test | 50 | 10 |

This is a small number of positives. Precision and recall on either split have wide intervals.

## Score a classifier

Write one JSON object per line: `arxiv_id`, `include` (true or false), `catalogue` (string or null).

```sh
python3 score.py data/train.jsonl predictions.jsonl
python3 score.py data/test.jsonl predictions.jsonl
```

The scorer prints totals only:

- n and the number of positives;
- precision, recall and F1 for `include`, each with a bootstrap 95% interval (2,000 resamples within strata);
- precision weighted to the corpus;
- catalogue accuracy on true positives.

Each gold paper needs a prediction. A missing prediction is an error. Extra predictions are ignored.

Do not tune a classifier on the test file.

## Licences

| Content | Licence |
| --- | --- |
| Titles and abstracts | arXiv metadata, CC0 1.0 |
| Labels, `LABELS.md`, `README.md`, `REPORT.md` and the `reason` text in `predictions/positives.jsonl` | CC BY 4.0 |
| Code | MIT |

This repository claims no rights over third-party paper text.
