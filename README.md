Scientific Conflict Detection

## Objective

This project compares zero-shot and one-shot prompting (few_shot) for detecting scientific disagreements from pairs of abstracts. Each prediction contains a conflicting claim, a conflict category and a short explanation. The predictions are evaluated against independently written gold labels.

## Paper pairs

| Pair | Paper A | Paper B |
| --- | --- | --- |
| 1 | [Neural Collaborative Filtering (He et al., 2017)](https://arxiv.org/abs/1708.05031) | [Neural Collaborative Filtering vs. Matrix Factorization Revisited (Rendle et al., 2020)](https://arxiv.org/abs/2005.09683) |
| 2 | [Attention is not Explanation (Jain and Wallace, 2019)](https://arxiv.org/abs/1902.10186) | [Attention is not not Explanation (Wiegreffe and Pinter, 2019)](https://arxiv.org/abs/1908.04626) |
| 3 | [The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks (Frankle and Carbin, 2019)](https://arxiv.org/abs/1803.03635) | [Rethinking the Value of Network Pruning (Liu et al., 2019)](https://arxiv.org/abs/1810.05270) |

## Setup

Prerequisites: Python 3 (Python 3.9 was used), pip, an OpenAI API key and available API credits. Run the following commands from the repository root in PowerShell:

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and set:

```ini
LLM_API_KEY=your_api_key_here
LLM_BASE_URL=https://api.openai.com/v1
LLM_MODEL=gpt-4o-mini-2024-07-18
```

Replace the placeholder with your own API key. Never commit or distribute `.env` or any real API key. The OpenAI API is billed separately from ChatGPT.

## Reproduce the experiments

The program expects `data/pair1/`, `data/pair2/` and `data/pair3/`, each with `abstract_a.txt` and `abstract_b.txt`. Keep the corresponding full PDFs and gold-label JSON files alongside the abstracts; these are not sent to the model. The two prompt templates are `prompts/zero_shot.txt` and `prompts/few_shot.txt`.

```powershell
python test_llm.py
python main.py
```

`test_llm.py` checks the API connection. `main.py` runs both strategies on each pair (six requests), parses and validates the JSON responses, and saves the predictions in `results/`. The same abstracts are used for both strategies. No model is trained or fine-tuned.

The reported configuration uses OpenAI `gpt-4o-mini-2024-07-18`, temperature `0` and JSON object response mode. To use another compatible model/provider, change `LLM_MODEL`, `LLM_BASE_URL` and `LLM_API_KEY` in `.env`. The provider must support the Chat Completions API and the requested JSON response mode (or the client must be adapted).

Before rerunning, back up the original results if you want to preserve them: the current implementation uses fixed output filenames. Model responses may vary even with the same configuration. The report refers to the original six runs, not to future reruns.

## Outputs and evaluation

- `results/pair{1,2,3}_zero_shot.json` and `results/pair{1,2,3}_few_shot.json`: model predictions with `conflicting_claim`, `conflict_type` and `explanation`.
- Corresponding `.raw.txt` files: original model responses saved by the experiment script.
- `results/evaluation.csv`: manual comparison with the gold labels, including category correctness, claim correctness and explanation quality (1–5).

| Strategy | Correct category | Correct claim | Mean explanation score |
| --- | ---: | ---: | ---: |
| Zero-shot | 0/3 | 3/3 | 3.67/5 |
| One-shot | 0/3 | 2/3 | 3.00/5 |

The category metric uses exact agreement with the gold labels; plausible alternative categories are discussed in the report. The evaluation is exploratory because it covers only three pairs and one run per strategy.

## Submission and AI assistance

The repository is intended to include the full papers, abstracts, personal gold labels, prompts, source code, recorded results, evaluation and report, together with the local `.git` history. Exclude `.env`, virtual environments and caches from the submission. ChatGPT assisted with paper discovery, part of coding and documentation; the gold labels were independently written by me.
