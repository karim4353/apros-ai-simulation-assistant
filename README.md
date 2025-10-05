# AI-Augmented Dynamic Simulation: Apros Thesis Starter

SAFETY & COMPLIANCE NOTICE: The materials in this repository are intended only for research, education, and prototyping. They must not be used as operational procedures or control logic for real nuclear facilities. Any integration or testing against production simulation environments (e.g., Fortum Apros instances tied to live plants) requires formal agreements, access control, and safety reviews. Before any such work, obtain all necessary approvals and adhere to applicable laws, regulations and corporate policies.

## Project Overview
This repository is a thesis-quality starter project demonstrating how Machine Learning can augment process simulation workflows (e.g., Fortum Apros). It provides a complete Python fallback so the project runs without Apros.

## Quickstart (5–10 minute demo)
See `tools/run_demo.sh` for an automated quick demo that:
1. Creates a Python virtual environment
2. Installs dependencies
3. Generates synthetic Apros-like data
4. Trains a tiny surrogate model
5. Runs a Bayesian optimization loop using the surrogate
6. Writes results and plots to `experiments/results/`

## Technical summary
- Surrogate model implemented with PyTorch (simple MLP). 
- Optimizer uses Bayesian optimization (scikit-optimize) to find input parameters.
- Adapter skeleton (`src/apros_ai/apros_adapter.py`) for Apros integration (file-exchange based) with placeholders: $[APROS_PATH], $[FORTUM_CONTACT], $[LICENSE_PLACEHOLDER].
- All experiments run end-to-end with the Python fallback in `surrogate/sim.py`.

## Thesis elevator pitch
AI-augmented simulation replaces expensive full-order simulation runs with learned surrogates and smart optimizers to accelerate design-space exploration while preserving safety through conservative validation and uncertainty quantification.

## Files of interest
- `notebooks/00_quick_demo.ipynb` — runnable demo notebook
- `src/` — Python package with models, optimizer, and adapter
- `surrogate/` — synthetic simulator and configs
- `experiments/` — automation scripts and example results
- `docs/` — methods, evaluation plan, and reproducibility notes

## How to cite
Please cite this starter project as a software artifact. Example BibTeX (placeholder):
```
@misc{ai-apros-starter2025,
  title = {{AI-Augmented Dynamic Simulation: Apros Thesis Starter}},
  author = {{Your Name}},
  year = {2025},
  howpublished = {\url{https://example.org/ai-apros-thesis-starter}}
}
```

