# Lab 3 Reflection

## 1. ROUGE and GPT-4o/Llama 3 summary quality

ROUGE-1 measures unigram overlap with a reference, so its score depends on that reference's vocabulary and selection of facts. A summary can preserve meaning through paraphrases and receive fewer token matches. Human readers also assess factual support, coverage and clarity, which lexical overlap cannot fully capture.

In my three comparisons, I preferred Llama 3 for Article 1 and GPT-4o for Articles 2 and 3. These choices matched the higher ROUGE-1 scores: 0.3497 versus 0.3492, 0.5128 versus 0.4113, and 0.4000 versus 0.3636. This run therefore provides no example of my preferred summary having lower ROUGE-1. The Article 1 difference is tiny; the important reason for my preference was Llama's correct attribution to NIRCam. GPT-4o incorrectly included MIRI in the composite.

I would add BERTScore F1 to assess contextual similarity between candidate and reference tokens. It can give semantically related wording credit. Source-based checks would still be needed to identify unsupported instrument claims and omitted findings. Multiple references would also reduce dependence on one person's wording.

## 2. Choosing GPT-4o or Llama 3 for confidential contracts

I would choose Llama 3 for a private contract-summary pilot, with inference running on infrastructure controlled by the startup. This choice depends on access to a suitable GPU and a monthly compute and operating cost within $500. Confidential documents would remain within that deployment boundary.

In the science task, GPT-4o responded in 5.759 seconds and Llama in 25.446 seconds. GPT-4o followed the three-paragraph instruction; Llama added an introductory block and made an unsupported general comparison about immune-response duration. My quality ratings were 4 and 3. I preferred Llama's Article 1 summary because it correctly attributed the deep-field image to NIRCam. These observations make source review and format checks necessary for the Llama pilot.

Llama's zero per-token API charge excludes GPU, maintenance and review costs. The budget must cover those costs at the intended document volume. I would test contract coverage, omitted obligations and unsupported terms before deployment, and require a reviewer to approve each summary.

## 3. Reducing key-claim validation failures

The scenario's 15% rejection rate points to a clear output-contract problem: each response must contain exactly three key claims. A prompt-side change would make this constraint explicit beside the field definition. The instruction would ask for three distinct claims supported by the article, show a JSON example with three list entries, and request a final count before returning the object. The example would demonstrate structure using neutral placeholder text, so it would not introduce facts into the article analysis.

A code-side change would retain the Pydantic length validator and use its failure message in one corrective retry. The correction prompt would include the original article, the rejected response, and the required list length. The returned JSON would then pass through the same validator. Recording the initial and corrected results would show whether the retry resolved the constraint violation. A separate review of the three claims would check their source support and distinctness. This keeps format recovery tied to the actual task and preserves the evidence needed to assess its success.

## 4. Explaining hallucination

An LLM creates an answer by predicting a plausible sequence of words from its training and the current prompt. Sometimes that sequence includes a convincing detail that has no factual support, such as a citation, date, or number. We call this a hallucination, and users can mistake its confident tone for evidence that the claim was checked.

During training, the model learns statistical relationships among tokens across many examples. Its prediction objective gives it no automatic guarantee that every generated proposition is true. Limited coverage of a topic, conflicting training examples, and a question that invites a precise answer can all contribute to unsupported completions. Increasing model size expands the capacity to represent patterns and knowledge. The underlying generation process still relies on learned probabilities, and a larger parameter count supplies no external fact-checking step. Reliable deployment therefore needs evidence outside the generated answer. Retrieved source passages, explicit uncertainty instructions, and claim-level verification can provide that evidence and expose unsupported details.
