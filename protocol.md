# Planned experiment

## Before training

Freeze the revision and tokenizer of facebook/nllb-200-distilled-600M. Use eng_Latn, lug_Latn and swh_Latn. Keep connected sentence families in the same split. Validate target language generation and length limits on training and validation examples only. If an example exceeds 512 input tokens, remove the affected family consistently and recalculate the budget before locking the test set.

## Training controls

Use rank 8, alpha 16, dropout 0.05 and q_proj and v_proj targets. Fix the optimizer, precision, initialization policy and constant learning rate of 0.0002 across adapted conditions. Use three epochs. Reuse the same within-pair order and batch boundaries for each seed. Each effective batch contains eight examples in each direction for one pair. Alternate pairs for the shared adapter.

The two systems see equal aggregate updates and active rank. The shared adapter receives twice as many updates as each individual bilingual adapter. Separate adapters require more total storage. Record trainable parameters, adapter bytes, non-padding tokens, GPU memory, training time and inference latency.

## Analysis

Use the final matched-budget checkpoint with four beams and a 512-token generation limit. Record SacreBLEU versions, signatures and denominators. Retain and flag blank, truncated and wrong-language outputs.

For each seed, compute the mean of English-to-Luganda and Luganda-to-English corpus chrF++ for C, then subtract the corresponding mean for B. Report both directions separately for BLEU and chrF++ and compare with A. Treat Swahili results and domain diagnostics as secondary.

Resample connected groups together in a paired bootstrap, preserving matched outputs across conditions and directions. Show seed-level effects, mean and spread. A single seed is a pilot. Scores alone cannot identify what linguistic patterns transferred.

## Remaining work

- Validate model revision, runtime and filtered counts.
- Lock splits and record run settings.
- Train the adapters if compute allows.
- Evaluate held-out translations and review meaning errors with qualified bilingual reviewers.
