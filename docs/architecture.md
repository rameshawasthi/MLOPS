# Experimental MLOps architecture

```mermaid
flowchart LR
    D[Reviewed input dataset] --> P[Preprocessing and vectorization]
    P --> T[Random forest training]
    T --> M[MLflow metrics and experiment records]
    T --> H[Optuna hyperparameter search]
    H --> M
    M --> R[Candidate model registration]
    P -. Optional, separately approved .-> W[Weights & Biases artifact logging]
```

The diagram reflects the individual historical scripts. It does not assert an automated, deployed or reproducible pipeline.

## Guardrails

The CI job parses Python source only. It does not import ML libraries, load serialized models, read datasets, contact MLflow or Weights & Biases, train a model or deploy an artifact.

Run the same test locally with `python3 -m unittest discover -s tests -v`.

The newly added ignore patterns prevent new untracked artifacts and local state from being added. They do not remove previously committed files or history; review those artifacts and data separately before redistribution.

Before end-to-end execution, document compatible dependencies, permitted data sources and output locations. Review local tracking settings, externally logged data, evaluation and credentials. Treat serialized model files as untrusted until verified.
