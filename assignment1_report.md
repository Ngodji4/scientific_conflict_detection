Engineering with Generative AI  |  Assignment 1

## 1\. Paper selection and reference answers

I used Wikipedia and ChatGPT to help identify candidate paper pairs in machine learning, prioritizing studies that explicitly revisit or challenge earlier findings and have openly accessible full texts. I wrote the three gold labels independently, using evidence from the papers. The selected pairs cover three kinds of disagreement:

**Pair 1:** He et al. (2017), *Neural Collaborative Filtering*, vs. Rendle et al. (2020), *Neural Collaborative Filtering vs. Matrix Factorization Revisited*. The reported advantage of neural similarities is challenged by a tuned dot-product baseline. Gold type: replication failure.

**Pair 2:** Jain \& Wallace (2019), *Attention is not Explanation*, vs. Wiegreffe \& Pinter (2019), *Attention is not not Explanation*. The latter challenges the definition and tests used to reject attention as explanation. Gold type: definition/scope mismatch.

**Pair 3:** Frankle \& Carbin (2019), *The Lottery Ticket Hypothesis: Finding Sparse, Trainable Neural Networks*, vs. Liu et al. (2019), *Rethinking the Value of Network Pruning*. The benefit of the original initialization over random reinitialization depends on experimental settings. Gold type: methodological disagreement.

## 2\. Experimental setup and prompts

I ran GPT-4o mini (gpt-4o-mini-2024-07-18) through the OpenAI API using temperature 0 and JSON object mode. Each pair was evaluated once per strategy (six runs), with identical abstracts across strategies and no gold labels in the input.

**Zero-shot prompt.** The common instructions below are followed by the two labeled abstracts.

```text
You are a scientific conflict detection assistant.
Analyze the following two scientific texts and identify their main scientific disagreement.
Choose one of the following conflict types:
- contradictory\_results
- methodological\_disagreement
- replication\_failure
- definition\_scope\_mismatch
- effect\_size\_disagreement
- outdated\_information
Return only a valid JSON object containing:
- conflicting\_claim: the main claim on which the papers disagree.
- conflict\_type: one of the categories listed above.
- explanation: two to four sentences explaining the disagreement.
Base your answer only on the provided texts. Do not invent evidence. Acknowledge uncertainty when the provided evidence is insufficient.

Paper A: {paper\_a}
Paper B: {paper\_b}
```

**One-shot prompt.** The same instructions are used, with the following fictional example inserted before the two labeled abstracts (file: few\_shot.txt).

```text
Illustrative fictional example:
Paper A: A study reports that a new image classification method improves accuracy compared to a standard baseline.
Paper B: A subsequent study finds that the improvement disappears when the baseline is properly optimized.
Expected output:
{
  "conflicting\_claim": "The new classification method improves accuracy over the standard baseline.",
  "conflict\_type": "methodological\_disagreement",
  "explanation": "Paper A reports improved accuracy, whereas Paper B finds no improvement after optimizing the baseline. The disagreement arises from differences in the experimental methodology."
}
Now analyze the following texts:
```



\---



## 3\. Results and comparison

All six runs produced valid JSON. Category correctness was measured by exact agreement with the gold label; claim correctness was judged semantically. Explanation quality was assessed on a 1–5 scale (1 = wrong; 5 = as good as the reference).

|Pair|Strategy|Gold type|Predicted type|Type correct|Claim correct|Quality /5|
|-|-|-|-|-|-|-|
|1|Zero-shot|Replication failure|Effect-size disagreement|No|Yes|4|
|1|One-shot|Replication failure|Effect-size disagreement|No|Yes|4|
|2|Zero-shot|Definition/scope mismatch|Methodological disagreement|No|Yes|4|
|2|One-shot|Definition/scope mismatch|Methodological disagreement|No|Yes|3|
|3|Zero-shot|Methodological disagreement|Effect-size disagreement|No|Yes|3|
|3|One-shot|Methodological disagreement|Contradictory results|No|No|2|

Zero-shot correctly identified 3/3 claims with a mean explanation score of 3.67/5; one-shot identified 2/3 claims with a mean of 3.00/5. Neither matched any of the gold categories (0/3 each). Thus, the extra example did not improve performance on this set. With only three pairs and one run per strategy, these findings are exploratory, not a general ranking of prompting methods.

## 4\. Failure analysis

**Pair 3, one-shot (2/5).** The model identified the ability of winning tickets to match the original network as the main disputed claim. However, the gold label concerns whether the original initialization provides an advantage over random reinitialization of the pruned subnetwork. The output also conflates fine-tuning with reinitialization and omits the learning rate, although the final sentence of Paper B’s abstract explicitly mentions it. The model may have focused on the general pruning result instead of the direct comparison with the Lottery Ticket Hypothesis.

**Category ambiguity.** In Pair 1, both strategies recognized that tuning reverses the comparison but chose effect-size disagreement, although the findings are not simply different magnitudes in the same direction. The gold label uses replication failure; methodological disagreement is also plausible because the later paper reuses published NCF results rather than rerunning NCF. In Pair 2, the zero-shot answer recognizes the importance of defining an explanation but selects methodological disagreement. Exact category agreement therefore does not fully capture the quality of the scientific reasoning.

## 5\. Are abstracts sufficient?

Abstracts were useful for detecting the broad disagreement (five of six claims correct), but they did not provide all the evidence needed to determine its nature and scope. Pair 1 lacked detailed baseline scores and test-set iteration selection; Pair 2 lacked diagnostic results and details of adversarial attention tests; Pair 3 lacked the quantitative learning-rate and pruning-type comparisons. Pair 3 also shows that relevant evidence may be present but overlooked.

## AI assistance

ChatGPT was used for paper discovery, part of coding and drafting documentation. I wrote the gold labels independently. The six recorded model outputs were generated by the OpenAI API and were not altered for evaluation.

