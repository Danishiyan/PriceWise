# PriceWise · Week 1

Can eight area-level features beat a single fixed prediction? On the California Housing test split, linear regression reduced mean absolute error (MAE) by **41.15%**. Its predictions missed the recorded area median by **$53,320 on average**, counting misses in either direction equally.

| Method | Test MAE | Test RMSE | Test R² |
|---|---:|---:|---:|
| Training mean | $90,607 | $114,486 | −0.0002 |
| Linear regression | $53,320 | $74,558 | 0.5758 |

## Reproduce the run
Open PriceWise.ipynb with a free Jupyter environment and restart the kernel, then run all cells. The first run downloads [California Housing](https://scikit-learn.org/stable/datasets/real_world.html#california-housing-dataset) via scikit-learn. For a command-line rerun from this folder, use Python 3.9 (tested with 3.9.6) and the pinned direct dependencies.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python rerun.py
```

The script runs the notebook in a new kernel, checks the outputs and writes PriceWise-rerun.ipynb. It preserves the original. The notebook checks data shape, finite values, target exclusion, split size, disjoint row indices and improvement over the baseline.

## Explain the decisions

- **Why use only the training mean?** A constant $207,194.69 gives a simple reference. Using the test prices to compute it would leak answers. The mean is specified in the brief. A median would minimise absolute error on the training rows.
- **Why fix the seed?** With the same row order and software, seed 42 reproduces the same 16,512 training and 4,128 test areas. Both methods face identical cases. One split cannot show how stable the result is across regions.
- **Why multiply by 100,000?** The target uses $100,000 units. An absolute error of 0.5332 is about $53,320. RMSE is larger because it gives large misses more weight. R² measures variation explained, not a percentage of correct prices.
- **What would you investigate next?** The model produced 15 negative predictions and one above $1 million. Check those rows for unusual feature combinations. The 965 capped targets near $500,000 obscure the true high end. These are 1990 area medians, unsuitable for valuing a specific home today. Tune future models using training folds only.
