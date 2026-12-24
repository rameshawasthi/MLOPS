# Machine Learning Operations (MLOps) Labs

An experimental MLOps learning workspace covering model preparation, experiment tracking, hyperparameter optimization and model registration using Python-based tools.

## Learning workflow

```mermaid
flowchart LR
    A[Source data] --> B[Preprocess and vectorize]
    B --> C[Train regression model]
    C --> D[Track metrics with MLflow]
    D --> E[Optimize with Optuna]
    E --> F[Evaluate and register model]
    B -.-> G[Weights & Biases artifacts]
```

This diagram summarizes the individual exercises; it is not a tested production pipeline.

## Repository map

| Path | Scope |
| --- | --- |
| [01-intro/](01-intro/) | Introductory duration-tracking notebook |
| [02-experiment-tracking/preprocess_data.py](02-experiment-tracking/preprocess_data.py) | Data processing and artifact logging with Weights & Biases |
| [train.py](02-experiment-tracking/train.py) | Random forest regression and MLflow RMSE tracking |
| [hpo.py](02-experiment-tracking/hpo.py) | Optuna hyperparameter search with experiment logging |
| [register_model.py](02-experiment-tracking/register_model.py) | Evaluation and model registration workflow |

## Review and reproduce

- Use a fresh virtual environment and derive compatible dependencies from the imports; no verified root dependency manifest is present.
- Inspect the training dataset and its permissions, local paths, CLI options and tracking configuration before running any script.
- Some examples use a local MLflow tracking endpoint; ensure the tracking server and artifact storage are configured intentionally.
- Weights & Biases logging can transmit information externally. Review repository configuration, credentials and data policies before enabling it.

## Offline validation

```bash
python3 -m unittest discover -s tests -v
```

The [CI workflow](.github/workflows/ci.yml) parses the four primary Python scripts without importing ML libraries, accessing datasets or contacting tracking services. See [architecture and guardrails](docs/architecture.md). The ignore rules cover new local artifacts but do not rewrite previously tracked history.

## Engineering backlog

Separate generated artifacts, local tracking databases and datasets from source control; add a reproducible dependency manifest, configuration examples and smoke tests. Document model evaluation and reproducibility before considering any deployment.

**Status:** Experimental learning repository. Commands, generated models and tracking integrations have not been independently run or validated.
