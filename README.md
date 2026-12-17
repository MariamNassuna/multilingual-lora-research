# Should English–Luganda and English–Swahili share a LoRA adapter?

Mariam Nassuna · Makerere AI Lab mentorship · Week 10 research design

**Status: proposed experiment.** The literature review and feasibility audit are complete. No results from this controlled comparison are available.

My [earlier translation experiments](https://github.com/MariamNassuna/african-language-machine-translation) produced similar scores for bilingual and multilingual adaptation. Differences in exposure made it difficult to isolate the effect of sharing. This study keeps the training examples and system-wide update budget fixed.

| Condition | Frozen NLLB base | Adapter strategy | Planned updates per seed |
|---|---|---|---:|
| A | Yes | Pretrained baseline | 0 |
| B | Yes | One bilingual adapter per pair | 1,515 each |
| C | Yes | One shared adapter for both pairs | 3,030 |

The primary outcome is the change in mean English–Luganda chrF++ across both directions, shared minus separate. A positive difference favors sharing under this protocol.

- [Literature review](literature.md) documents 21 papers, their limitations and implications.
- [Protocol](protocol.md) specifies the controls, evaluation and remaining work.
- Run `python3 budget.py` to check the proposed batch and update totals. It uses no training data and does not train a model.

Source: my Week 8 focused review and Week 10 manuscript draft. The full manuscript and underlying data remain outside this private repository.
