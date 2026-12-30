# What is this house worth?

Someone wants a quick estimate of home values for areas in California, without sending a person to each place. How close can a simple model get, and where should nobody trust it?

**Answer:** on 4,128 areas it had never seen, the model is off by about 43,000 dollars on average. Always guessing the mean is off by about 91,000. It is useful for a first estimate inland. It is not good enough at the coast, or for homes above 500,000 dollars.

![Map of California: homes cost most along the coast, around San Francisco and Los Angeles](charts/map_prices.png)

## How the model got better

Mean absolute error on the validation rows, in dollars:

| Model | Error |
|---|---|
| Always the mean | 92,479 |
| Line on the raw columns | 50,102 |
| Line with ratios and logarithms | 48,288 |
| Curves of degree 2 with Ridge (alpha 10) | 43,217 |

The last one is the final model. Its error on the test rows, opened once at the end, is 43,182.

A model of degree 3 had a lower average error, 41,866. I did not choose it, because it valued one strange area at 3.3 million dollars instead of 137,500.

## Where it is wrong

- **The cap.** Every area above 500,000 dollars is written down as 500,001. The model is off by about 113,000 there, and too low in about four of five cases.
- **The water.** Homes right at the ocean cost far more than the model says. The dark blue dots on the [map of errors](charts/map_errors.png) follow the coast line.
- **Strange areas.** A few predictions are impossible, such as a value below zero.

## What is in here

- `analysis.ipynb`: the whole work, step by step
- `price.py`: trains the final model, prints its error and values one example area
- `charts/`: the two maps

## Run it

```bash
pip install pandas matplotlib scikit-learn notebook
python price.py
```

Both files read `../../data/houses/california_houses.csv`, the copy inside the `data-exercises` repository.

## Data

One row for each of 20,640 small areas, from the census of 1990. R. K. Pace and R. Barry, *Sparse Spatial Autoregressions* (1997), in the version from Aurélien Géron's [handson-ml2](https://github.com/ageron/handson-ml2).
