# Translation model adaptation and evaluation

Focused review by Mariam Nassuna, November 2026. The project implications are my interpretations.

## R01 Gender Bias in Machine Translation

Savoldi et al. (2021). Transactions of the Association for Computational Linguistics 9. Primary source.

Aim. Organize definitions, evaluation and mitigation of gender bias in MT.

Method. Critical survey with a sociotechnical framework; not a new Luganda experiment.

Data or sample. Prior MT studies and benchmarks; no single experimental sample.

Finding. Bias definitions and measurements differ across languages and settings; technical mitigation needs context.

Limitations. The review identifies narrow gender conceptualizations, limited language coverage and proxies that capture only parts of the phenomenon.

What this means for my project. For my project, I need to check what gender the source actually gives before judging the English pronouns. Equal pronoun counts alone would not establish fairness.

## R02 The FLORES-101 Evaluation Benchmark for Low-Resource and Multilingual Machine Translation

Goyal et al. (2021). arXiv 2106.03193 first released 2021. Primary source.

Aim. Create a consistent multilingual evaluation resource.

Method. Professional translation with iterative quality assurance and aligned multilingual sentences.

Data or sample. 3,001 English Wikipedia sentences translated into 101 languages.

Finding. Aligned, professionally checked data enables comparisons across many translation directions.

Limitations. Scope observation: the source material is English Wikipedia; this is not a maternal-health or gender-specific benchmark.

What this means for my project. I would keep a general test alongside a separately checked Luganda health test, because FLORES does not establish clinical accuracy.

## R03 Machine Translation for African Languages: Community Creation of Datasets and Models in Uganda

Akera et al. (2022). AfricaNLP workshop at ICLR 2022. Primary source.

Aim. Build locally relevant Ugandan translation resources with community expertise.

Method. Local translator recruitment, prompt and English seed creation, translation and validation; multilingual model experiments.

Data or sample. English plus Luganda, Runyankole, Acholi, Lugbara and Ateso; Table 1 lists 40k Luganda and 25k per other language.

Finding. Community collection supports useful translation resources and emphasizes locally relevant topics.

Limitations. The authors discuss dialect and translator variation and ambiguity when reversing English-origin translations into English because the Ugandan pronouns do not distinguish he and she.

What this means for my project. I should not call an English pronoun a gender error just because it differs from the reference when the Luganda source leaves gender open.

## R04 A Few Thousand Translations Go a Long Way! Leveraging Pre-trained Models for African News Translation

Adelani et al. (2022). NAACL 2022. Primary source.

Aim. Adapt pretrained translation models to African languages and new domains.

Method. Create MAFAND-MT and compare fine-tuning and transfer strategies.

Data or sample. News translation for 16 African languages, including languages absent from initial pretraining.

Finding. Small amounts of high-quality translation data can support effective language and domain adaptation.

Limitations. Appendix G reports low scores for some languages, limited deep human evaluation and domain and language differences that affect quality.

What this means for my project. I would treat my short adaptation runs as pilots, keep negative results and check terminology and medical meaning separately.

## R05 No Language Left Behind: Scaling Human-Centered Machine Translation

NLLB Team et al. (2022). arXiv 2207.04672 version 3. Primary source.

Aim. Expand low-resource translation coverage to 200 languages.

Method. Data mining, multilingual mixture-of-experts training, FLORES-200 evaluation, human assessment and toxicity analysis.

Data or sample. More than 40,000 evaluated directions across 200 languages.

Finding. Large multilingual translation improves broad coverage and benchmark performance.

Limitations. Appendix E describes a research model for single sentences; medical/legal production use and document translation are outside intended use, and long inputs can lose quality.

What this means for my project. My smaller adapted NLLB models still need their own domain evaluation. The paper does not validate my specific saved models.

## R06 MADLAD-400: A Multilingual And Document-Level Large Audited Dataset

Kudugunta et al. (2023). arXiv 2309.04662 version 1. Primary source.

Aim. Improve multilingual data quality and extend translation coverage.

Method. Audit CommonCrawl language partitions and train multilingual translation models.

Data or sample. 419-language monolingual corpus; released translation models cover over 450 languages.

Finding. Manual auditing changes dataset inclusion and filtering; broad translation models can be competitive.

Limitations. Section 7 states that many auditors were non-speakers, subtle noise could remain, tail languages were domain-skewed and model evaluation covered only 204 corpus languages.

What this means for my project. Broad language support does not replace bilingual Luganda review. My 16-pair MADLAD pilot is too small for a general ranking.

## R07 Gender Bias Evaluation in Machine Translation for Amharic Tigrinya and Afaan Oromoo

Sewunetie et al. (2024). Gender-Inclusive Translation Technologies 2024. Primary source.

Aim. Develop gender-bias benchmarks for three under-resourced African languages.

Method. Construct parallel gender-balanced examples and evaluate Google Translate with human assessments and user perceptions.

Data or sample. 2,400 gender-balanced sentences translated into Amharic, Tigrinya and Afaan Oromoo.

Finding. The study identifies substantial gender-biased behavior in its evaluated commercial-system outputs.

Limitations. Section 8 limits coverage to three language pairs and professional-name imbalance rather than all sources of gender bias.

What this means for my project. I would adapt the evaluation to Luganda grammar and health roles, rather than assume this paper’s bias rates apply to my models.

## R08 What the Harm? Quantifying the Tangible Impact of Gender Bias in Machine Translation with a Human-centered Study

Savoldi et al. (2024). EMNLP 2024. Primary source.

Aim. Measure user effort and costs associated with gender-biased translations.

Method. Controlled post-editing with behavioral measures of time, edits and estimated financial costs.

Data or sample. 88 participants; English into Italian, Spanish and German across multiple datasets and user groups.

Finding. Feminine post-editing imposed greater effort and costs; existing automatic bias scores did not fully reflect those disparities.

Limitations. Section 7 notes gender-rich selected data and three well-supported language pairs; findings may not generalize to differently marked or lower-quality language settings.

What this means for my project. A later Luganda study could measure understanding and correction effort. My current counts do not measure harm to patients or translators.

## R09 AfriMTE and AfriCOMET: Enhancing COMET to Embrace Under-resourced African Languages

Wang et al. (2024). NAACL 2024. Primary source.

Aim. Make translation metrics better reflect human judgments for African languages.

Method. Human direct assessment and simplified MQM annotations; African-centric encoder-based metrics.

Data or sample. Human evaluation data for 13 African languages.

Finding. AfriCOMET improves agreement with human assessment in the evaluated setting.

Limitations. The limitations section reports inconsistent gains across language pairs, encoder coverage gaps and adequacy-centered training that leaves fluency questions open.

What this means for my project. I would check a metric for the exact language, domain and errors being studied. My existing Luganda COMET coverage flag is still a limitation.

## R10 Watching the Watchers: Exposing Gender Disparities in Machine Translation Quality Estimation

Zaranis et al. (2025). ACL 2025. Primary source.

Aim. Test whether quality-estimation metrics themselves favor gendered forms.

Method. Minimal contrastive translations, with ambiguous and contextually explicit gender, plus filtering and decoding analyses.

Data or sample. Multiple datasets and domains; English into grammatical-gender languages; neutral-form analysis includes Italian, Spanish and German.

Finding. Many tested metrics favored masculine or gendered forms and could affect data selection and decoding.

Limitations. The authors limit analysis to sentence-level MT, relatively restricted syntactic variation and particular context-integration and prompting choices.

What this means for my project. I need to examine the scoring system as well as the translator, because an automatic metric may also have gender preferences.

## R11 AFRIDOC-MT: Document-level MT Corpus for African Languages

Alabi et al. (2025). EMNLP 2025. Primary source.

Aim. Evaluate translation beyond isolated sentences in African languages.

Method. Human-translated documents; sentence and pseudo-document NMT/LLM benchmarks, automatic and human assessment.

Data or sample. 334 health and 271 technology news documents; English, Amharic, Hausa, Swahili, Yoruba and Zulu.

Finding. Models trained on sentences struggle with longer documents; generation and evaluation problems remain.

Limitations. Section 8 describes five-language coverage, context limits, limited model/prompt choices and unreliable document-level metric discrimination.

What this means for my project. This corpus does not include Luganda. I would add checked dialogue or document context before making health-use claims from my sentence tests.

## R12 AfriScience-MT: Towards Decolonizing Science in Africa through Text Translation

Abdulmumin et al. (2026). EMNLP 2026. Primary source.

Aim. Create scientific translation data and terminology for African languages.

Method. Professional translators and science communicators prepare summaries and terminology; benchmark sentence and document translation.

Data or sample. Summaries of 230 scientific papers; six African languages including Luganda; 11 domains.

Finding. Domain-specific data matters; sentence and document settings yield different system behavior.

Limitations. The paper reports uneven domains, six-language coverage and no systematic native bilingual expert MQM evaluation of system outputs; terminology is not presented as a universal standard.

What this means for my project. This paper connects to my terminology work, but I keep its corpus separate from the Sci-Math-Bio glossary and pinned M2M100 checkpoint.

## R13 Beyond English-Centric Multilingual Machine Translation

Fan et al. (2021). Journal of Machine Learning Research 22(107). Primary source.

Aim. Translate directly between many languages without requiring English as a pivot.

Method. M2M-100 combines large-scale parallel mining with dense and language-specific model capacity.

Data or sample. 100-language many-to-many translation setting.

Finding. Direct multilingual training improves non-English translation relative to English-centric comparisons.

Limitations. Scope observation: fixed language coverage and mined web data do not establish performance for a new language or clinical domain.

What this means for my project. I need to separate the starting checkpoint’s training from my later fine-tuning when explaining multilingual gains.

## R14 Quality at a Glance An Audit of Web-Crawled Multilingual Datasets

Kreutzer et al. (2022). TACL 10 50–72. Primary source.

Aim. Check whether multilingual web corpora contain usable text in their labeled languages.

Method. Human audits classify language correctness and content quality in sampled corpus lines.

Data or sample. 205 language-specific corpora from five web-crawled dataset collections; typically 100 sampled lines per audit.

Finding. Large multilingual resources can contain serious wrong-language and unusable-content problems.

Limitations. Sampling is not uniform across all datasets; small samples and some non-proficient auditors limit conclusions.

What this means for my project. I would check language identity and sentence alignment before testing whether adding more adaptation data helps.

## R15 LoRA Low Rank Adaptation of Large Language Models

Hu et al. (2022). ICLR 2022; arXiv first release 2021. Primary source.

Aim. Reduce trainable parameters during adaptation.

Method. Freeze pretrained weights and learn low-rank update matrices.

Data or sample. Language understanding and generation experiments, including RoBERTa, DeBERTa, GPT-2 and GPT-3 settings.

Finding. Low-rank updates can match or exceed selected full fine-tuning baselines at lower adaptation cost.

Limitations. Section 4.2 discusses task-switching and batching constraints; the study mainly adapts attention weights and leaves broader combinations for future work.

What this means for my project. I would compare LoRA with matched alternatives. Using fewer trainable parameters does not guarantee better Luganda results or retention.

## R16 MT-GenEval A Counterfactual and Contextual Dataset for Evaluating Gender Accuracy in Machine Translation

Currey et al. (2022). EMNLP 2022 4287–4299. Primary source.

Aim. Measure gender accuracy with counterfactual and contextual tests.

Method. Construct parallel examples and gender contrasts, including evidence from surrounding context.

Data or sample. English into eight languages with grammatical gender.

Finding. Controlled contrasts reveal errors hidden by general translation scores.

Limitations. Section 7 limits gender to female/male, language directions and example types; annotation and reference-based matching introduce further constraints.

What this means for my project. I could use the controlled-source idea, but the examples and scoring would need to fit ambiguity in Luganda.

## R17 Language-Family Adapters for Low-Resource Multilingual Neural Machine Translation

Chronopoulou Stojanovski and Fraser (2023). LoResMT 2023 59–72. Primary source.

Aim. Share adaptation capacity among related languages.

Method. Compare mBART language-family, language-pair and shared adapters, including embedding adaptation.

Data or sample. English into 17 low-resource languages, including languages absent from base pretraining.

Finding. Family-based sharing can improve selected low-resource translation settings.

Limitations. Limitations identify inherited Common Crawl biases and absence of explicit fluency and factuality evaluation.

What this means for my project. I would compare family-based and shared adaptation with the same data and update budget. Related languages may still give different outcomes.

## R18 Seamless Multilingual Expressive and Streaming Speech Translation

Seamless Communication et al. (2023). arXiv 2312.05187 first released 2023. Primary source.

Aim. Extend multilingual translation to improved speech/text, expressive and streaming systems.

Method. Introduce SeamlessM4T v2 and related expressive and streaming components with responsible AI evaluation.

Data or sample. Multilingual speech and text resources, with task-specific FLEURS and other evaluations.

Finding. One family supports multiple translation modalities; component results have different tasks and language coverage.

Limitations. Appendix A notes Wikimedia-domain testing with limited other-domain investigation; model cards identify residual toxic, biased or false outputs.

What this means for my project. My text-only Luganda pilot is an initial check. I would need a separate domain test before making broader claims.

## R19 Unlocking Parameter-Efficient Fine-Tuning for Low-Resource Language Translation

Su et al. (2024). Findings of NAACL 2024 4217–4225. Primary source.

Aim. Identify useful parameter-efficient adaptation architectures for low-resource MT.

Method. Compare eight PEFT methods and 15 architectures using mBART with in-domain and out-of-domain evaluation.

Data or sample. Four South Asian languages with non-Latin scripts.

Finding. Several architectures outperform selected baselines; adaptation design matters across domains.

Limitations. Scope observation: four languages, one base-model family and automatic evaluation do not establish a universal best adapter.

What this means for my project. I would compare more than one adapter design or sharing method on the same Luganda test.

## R20 Conditions for Catastrophic Forgetting in Multilingual Translation

Liu and Niehues (2025). MRL 2025 347–359. Primary source.

Aim. Explain when adaptation harms previously supported translation.

Method. Controlled comparisons vary data/model scale, architecture and full or parameter-efficient adaptation.

Data or sample. English-centric multilingual translation experiments at selected model scales.

Finding. Forgetting depends on adaptation conditions; LoRA alone does not guarantee retention.

Limitations. Limitations state English-centric coverage, compute-constrained model scales and restriction to MT.

What this means for my project. I would check whether Luganda and Swahili performance is retained while measuring gains on an added language, and report uncertainty.

## R21 Completely Modular Fine-tuning for Dynamic Language Adaptation

Cao et al. (2026). Findings of EACL 2026 4828–4845. Primary source.

Aim. Support modular addition of less-supported languages.

Method. Learn separate input/output low-rank modules and combine them for translation.

Data or sample. Four less-supported languages, 12 directions and an 8B language-model setting.

Finding. Modularity offers efficient adaptation in the tested configurations.

Limitations. Limitations include weighted module merging, limited languages/model scales and English-centric composition.

What this means for my project. Modular sharing is an idea for later testing. This LLM result does not show that my NLLB adapters will combine in the same way.
