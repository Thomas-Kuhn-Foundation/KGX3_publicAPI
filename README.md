# KGX3 | Public API & Scientific Benchmarks

**Epistemic classification of scholarly research.**

Developed by the [Thomas Kuhn Foundation](https://thomaskuhnfoundation.org), KGX3 is an epistemic classification engine designed to examine how scholarly work relates to established models, conceptual tensions and paradigm change. Its public API is hosted by [PreprintWatch](https://preprintwatch.com).

This repository is the starting point for researchers, developers and institutions seeking to understand KGX3, integrate the public API and examine its scientific benchmarks. It contains the API client, executable examples, research notebooks and methodological documentation. It does not contain the proprietary inference engine.

## What does KGX3 measure?

Citation counts tell us something about scholarly attention. They do not directly describe whether a paper consolidates an existing framework, challenges an established model or proposes a different way of understanding a problem.

KGX3 addresses this distinction through a five-stage operational taxonomy inspired by Thomas Kuhn's theory of scientific revolutions.

| Epistemic stage | Interpretation |
| --- | --- |
| **1. Normal Science** | Extending or refining an established framework |
| **2. Model Drift** | Emerging tensions, adjustments or departures within existing models |
| **3. Model Crisis** | Challenges to the adequacy of an existing model |
| **4. Model Revolution** | Substantial conceptual or explanatory reorganisation |
| **5. Paradigm Change** | A more fundamental departure from an existing paradigm |

These are interpretive classifications of individual works, not citation rankings, quality scores or proof that a disciplinary revolution has taken place. Historical notebooks sometimes use *Paradigm Shift* as the fifth-stage label.

Read [the scientific introduction](docs/SCIENCE.md) for the interpretation and limitations of the taxonomy.

## How KGX3 works

```mermaid
flowchart LR
    A["Research paper PDF"] --> C["KGX3 public API"]
    B["Title and abstract (META0)"] --> C
    C --> D["Epistemic stage"]
    C --> E["Paradigm framing"]
    C --> F["Highlights"]
    D --> G["Research and benchmark analyses"]
    H["OpenAlex citation metadata"] --> G
```

Two submission modes are documented in the public notebooks:

- **PDF mode:** submit a title and a publicly accessible PDF URL, using a key authorised for document analysis.
- **META0 mode:** submit a title and abstract using a META0-enabled key. The historical route validator also requires a placeholder PDF URL, which this mode is reported to ignore.

Citation data are introduced separately in the scientific benchmarks, not in the documented META0 inference payload. The separate iKuhn CoreSignal notebook uses a different service and credential; it is not interchangeable with this endpoint.

## Quick start

The client requires Python 3.10 or later and a valid API credential for your chosen mode. Obtain credentials and applicable service terms through the Foundation or PreprintWatch; this repository does not distribute working keys.

### 1. Install

```bash
git clone https://github.com/Thomas-Kuhn-Foundation/KGX3_publicAPI.git
cd KGX3_publicAPI
python -m pip install -e .
```

### 2. Configure a credential

Set the environment variable `KGX3_API_KEY` securely or retrieve the key from a secret manager. For interactive Python or Jupyter, you can use the hidden prompt in the example below. Never commit a real credential to the repository.

### 3. Classify a work using its metadata

```python
from getpass import getpass
from kgx3 import KGX3Client, analysis_fields

# Use a META0-enabled key.
with KGX3Client(getpass("KGX3 META0 key: ")) as client:
    result = client.submit_metadata(
        title="Title of your research paper",
        abstract="Replace this with the paper's actual abstract."
    )
    print(analysis_fields(result))
```

The extracted result contains the normalised stage, raw stage label, paradigm framing and highlights. The complete service response remains available in `result`. The example text is illustrative and should be replaced with actual authorised metadata.

### 4. Analyse a PDF instead

```python
from kgx3 import KGX3Client

# KGX3_API_KEY must contain a PDF-mode credential.
with KGX3Client() as client:
    result = client.submit_pdf(
        title="Title of your research paper",
        pdf_url="https://example.org/paper.pdf"
    )
    print(result)
```

Replace the illustrative URL with the URL of an accessible research paper.

### 5. Process a collection of papers

Prepare a CSV with `title`, `abstract` and optionally `doi` columns. With a META0 key set in the environment:

```bash
python -m kgx3 batch examples/input.csv results.jsonl
```

The supplied input CSV is synthetic and demonstrates the format. Replace it with your own corpus. The batch client saves per-row results and resumes unattempted rows when run against the same unchanged input. Errors remain explicit and are not automatically resubmitted. Use a new output file when changing the input or service configuration.

For individual CLI calls, run `python -m kgx3 --help`.

## API at a glance

| Property | Value |
| --- | --- |
| Method | POST |
| Endpoint | `https://preprintwatch.com/wp-json/pw-kgx3/v1/submit` |
| Authentication | X-API-Key request header |
| Request format | JSON |
| META0 inputs | title, abstract, placeholder pdf_url |
| PDF inputs | title, pdf_url; optional email |
| META0 result fields | stage_display, paradigm_framing, highlights inside kgx3_analysis |

The public API reference is reconstructed from the notebook contract. Server-side details, current quotas, key eligibility, pricing and exact live response behaviour must be confirmed with the service operator.

See the [full API reference](docs/API.md) and [Python, cURL and JavaScript examples](examples/README.md).

## Scientific benchmarks

The repository contains two historical validation studies examining relationships between KGX3 classifications and citation behaviour. The original studies use OpenAlex metadata and KGX3 META0 inference.

| | STEM | Humanities and social sciences |
| --- | --- | --- |
| Target corpus | 500 papers | 500 papers |
| Disciplines | Physics, biology, computer science, medicine, astronomy | Economics, linguistics, sociology, psychology, philosophy of science |
| Valid classifications | 453 (90.6%), saved analysis | 284 (56.8%), manuscript report; saved correlation analysis includes 261 |
| Global eta squared | 0.0529, saved analysis | 0.087, saved master chart; manuscript reports 0.136 |
| Main analyses | ANOVA, Kruskal–Wallis, Tukey HSD, PCA, clustering | ANOVA, Kruskal–Wallis, annualised citations, robust OLS, spline modelling |

The STEM benchmark reports significant differences across stage categories in log-transformed citation counts (ANOVA p = 0.000067; Kruskal–Wallis p = 0.0013), but the overall Spearman rank correlation is not significant. The saved HSS robust regression reports a positive stage coefficient (0.2489, p = 0.009) after adjustment for field and publication age.

These findings are external empirical correlates of the stage labels, not gold-standard classification accuracy or proof of causation. The HSS manuscript and saved outputs differ; the original historical corpus and results CSVs are not present. Exact replication and reconciliation require those snapshots. The notebook records are preserved rather than silently recalculated.

See [benchmark methodology, recorded results and reproducibility limitations](docs/BENCHMARKS.md).

## Explore the notebooks

| Notebook | Start here if you want to... |
| --- | --- |
| [KGX3Demo](notebooks/KGX3Demo.ipynb) | Interactively submit a PDF URL and inspect the response using Gradio |
| [KGX3_publicBench](notebooks/KGX3_publicBench.ipynb) | Study STEM corpus construction, META0 inference and multivariate citation analysis |
| [KGX3 HSS benchmark](notebooks/KGX3_Benchmark_Humanities%26SocialSciences.ipynb) | Examine the application of the taxonomy to humanities and social sciences |
| [KGX3_Metadata_CoreSignal](notebooks/KGX3_Metadata_CoreSignal.ipynb) | Explore the separate historical iKuhn metadata pathway and its reported confidence extraction |

Follow the [notebook execution guide](notebooks/README.md) before running these in Google Colab or Jupyter. Notebook dependency ranges are provided in [requirements-notebooks.txt](requirements-notebooks.txt).

## Repository guide

| Location | Purpose |
| --- | --- |
| [kgx3/](kgx3/) | Lightweight Python client and command-line interface |
| [examples/](examples/) | Executable Python and Node.js examples, cURL instructions and sample CSV |
| [notebooks/](notebooks/) | Original research workflows and interactive demo |
| [docs/](docs/) | API reference, scientific foundations and benchmark guide |
| [tests/](tests/) | Offline client and batch-processing tests |
| [SECURITY.md](SECURITY.md) | Credential handling and responsible API use |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Contribution and local verification instructions |
| [CITATION.cff](CITATION.cff) | Repository citation metadata |

## Verify the client locally

```bash
python -m unittest discover -s tests -v
```

The tests use mocked HTTP responses and do not need API keys or network access. Nine tests passed locally with Python 3.13.5 at the toolkit completion commit. No GitHub Actions workflows are used. Live API integration and historical benchmark re-execution were not part of this verification.

## Responsible use and citation

Use KGX3 as an epistemic research instrument. Do not interpret its labels as definitive measures of scientific merit, research integrity, author quality or predictive citation impact. Submit only material you are authorised to share with the remote service.

When referencing the software or benchmarks, cite the Thomas Kuhn Foundation, the relevant notebook and the exact repository commit. The repository provides [citation metadata](CITATION.cff). No explicit software licence has yet been published in this repository; public visibility does not itself confer an open-source licence.

---

**Thomas Kuhn Foundation** · [Foundation website](https://thomaskuhnfoundation.org) · [PreprintWatch](https://preprintwatch.com) · [Repository issues](https://github.com/Thomas-Kuhn-Foundation/KGX3_publicAPI/issues)
