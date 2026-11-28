# KGX3 notebooks

These notebooks are the research baseline for the public API repository. They can be opened in Jupyter or Google Colab. The demo and CoreSignal notebook require credentials; the two benchmarks require META0-enabled credentials. Set them in your environment or enter them at the hidden prompt. Never save a key in a notebook or its output.

## Notebook index

| Notebook | Input | Output |
| --- | --- | --- |
| [KGX3Demo](KGX3Demo.ipynb) | Title, public PDF URL, optional email | Interactive JSON response |
| [KGX3_Metadata_CoreSignal](KGX3_Metadata_CoreSignal.ipynb) | CSV: Study ID, Title, Abstract, DOI | CSV with parsed stage, inferred confidence and date |
| [KGX3_publicBench](KGX3_publicBench.ipynb) | OpenAlex STEM corpus and META0 key | Corpus CSV, result CSV, statistics and plots |
| [KGX3_Benchmark_Humanities&SocialSciences](KGX3_Benchmark_Humanities%26SocialSciences.ipynb) | OpenAlex HSS corpus and META0 key | Corpus CSV, result CSV, statistics and plots |

## Environment

Google Colab is the original execution environment. In a local environment install the packages listed in [requirements-notebooks.txt](../requirements-notebooks.txt). These version ranges are a starting point, not the exact historical dependency lock. The notebooks also contain installation cells. Colab-specific imports, uploads and /content paths require adaptation for local Jupyter.

- Demo: enter the PDF-mode key through `KGX3_API_KEY` or the hidden prompt. Public Gradio sharing is disabled by default. Only set `KGX3_GRADIO_SHARE=1` if you explicitly intend to share a session with others and understand that they may submit using your credential. A public share link is not an authentication boundary. Colab may require an explicitly enabled share link; use local Jupyter for private execution.
- CoreSignal: use `IKUHN_API_KEY`. Upload a CSV with the four exact headers. The notebook sends abstracts and titles to the separate iKuhn service; only use authorised material. The regex parser and self-reported confidence are historical exploratory logic, not the public KGX3 schema.
- STEM: run corpus construction, then one of the Stage 2 ingestion variants, then the statistical/visualisation sections and Stage X. Do not execute every duplicated analysis variant indiscriminately; some reuse files and use different stage mappings.
- HSS: run the corpus builder and META0 ingestion first, then the saved plotting, regression and summary cells. Check FORCE_REPROCESS before executing.

For the original historical results and limitations, see [Benchmark guide](../docs/BENCHMARKS.md). The original 2025 datasets are not distributed in this repository; fresh API retrieval may produce different data and results.
