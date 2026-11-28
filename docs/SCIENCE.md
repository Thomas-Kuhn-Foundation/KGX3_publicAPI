# Scientific interpretation of KGX3

KGX3 is described in the Foundation notebooks as an epistemic classification engine inspired by Thomas Kuhn's account of scientific change. The unit analysed is an individual scholarly work, not an entire discipline. The stage refers to how that work is framed relative to existing theories, models and problems. A paper-level label does not establish that a disciplinary paradigm shift has actually occurred.

## Five-stage operational taxonomy

These are explanatory summaries of the notebook terminology, not the private inference rules or verbatim server definitions.

| Stage | Interpretation |
| --- | --- |
| Normal Science | Research primarily works within established frameworks, extending or refining them. |
| Model Drift | Research suggests tensions, departures or adjustments within prevailing models. |
| Model Crisis | Research foregrounds unresolved problems or challenges to a model's adequacy. |
| Model Revolution | Research proposes substantial conceptual or explanatory reorganisation. |
| Paradigm Change | Research is framed as a more fundamental departure from the prevailing paradigm. |

The notebooks sometimes use Paradigm Shift for the final stage. New client code normalises that alias to Paradigm Change and preserves the raw label. An unknown label remains an explicit error. Historical notebook analyses are retained rather than silently recalculated using this normalisation.

## Why citations are used in the benchmarks

The benchmark pipeline separates textual inference from bibliometric analysis: titles and abstracts are submitted to META0, then citation counts obtained from OpenAlex are associated with resulting stage labels. Citation counts are not part of the documented META0 payload. The client cannot independently audit the remote engine's internals.

Citation magnitude, annualised citation rates, effect sizes and field-level variation provide external correlates of the labels. They do not constitute a gold-standard human-labelled validation dataset, establish causal influence or prove classification accuracy. In particular, a non-significant rank correlation can coexist with significant differences among categories.

The original notebooks describe KGX3 as deterministic. Repeated identical requests, a frozen service version and agreement measurements would be required to establish deterministic repeatability independently. A correlation between citation means and dispersions does not measure repeatability.

## Reading the evidence

See [Benchmark guide](BENCHMARKS.md) for recorded results, differences between narrative and saved output, and replication requirements. For general conceptual background, see Thomas S. Kuhn, *The Structure of Scientific Revolutions* (University of Chicago Press, 1962). The five operational labels above are KGX3's adaptation; they are not presented as a verbatim five-stage taxonomy from Kuhn's book.
