# data-exercises

Exercises for The Luit Project, a hands-on course in data analytics and machine learning. Each folder belongs to one lesson. Do an exercise when its lesson tells you to.

## Set up once

```bash
git clone git@github.com:trishnav/data-exercises.git
cd data-exercises
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```

On a Mac or Linux, use `python3 -m venv .venv` and `source .venv/bin/activate` instead. In every new terminal, run the `source` line again before you start.

The machine learning path needs a few more packages. Its lessons tell you when to run `pip install -r requirements-ml.txt`, `requirements-torch.txt` and `requirements-llm.txt`.

## What is in a folder

- `README.md` explains the task.
- One or more files to fill in: `.sql`, `.py`, `.csv` or `.md`.
- `test_*.py` checks your work. Only the first test runs at the start. When it passes, delete the next `@pytest.mark.skip` line.
- `solution/` holds one way to solve it. Look only after your own tests pass.

## The routine for every exercise

```bash
git switch main
git pull
git switch -c sql-02-filtering
# solve it, then test it
pytest sql/02_filtering
git add sql/02_filtering
git commit -m "Solve filtering exercise"
git push -u origin sql-02-filtering
```

Then open a pull request on GitHub, merge it into `main`, and delete the branch.

## Data analytics

### Foundations

| Folder | Lesson |
|---|---|
| [`git/01_hello_data`](git/01_hello_data) | Your Git Routine |
| [`git/02_branch_and_merge`](git/02_branch_and_merge) | Your Git Routine |
| [`git/03_commit_messages`](git/03_commit_messages) | Commit Messages |
| [`git/04_readme`](git/04_readme) | Writing a README |
| [`spreadsheets/01_first_look`](spreadsheets/01_first_look) | Spreadsheet Basics |
| [`spreadsheets/02_formulas`](spreadsheets/02_formulas) | Formulas That Count |
| [`spreadsheets/03_lookups`](spreadsheets/03_lookups) | Lookups |
| [`spreadsheets/04_cleaning`](spreadsheets/04_cleaning) | Cleaning Messy Data |
| [`spreadsheets/05_pivot_tables`](spreadsheets/05_pivot_tables) | Pivot Tables |
| [`spreadsheets/06_charts`](spreadsheets/06_charts) | Charts That Say Something |

Project: **Where Does the Money Go?** ([sample solution](projects/where-does-the-money-go))

### SQL

| Folder | Lesson |
|---|---|
| [`sql/01_first_queries`](sql/01_first_queries) | Databases and SQL |
| [`sql/02_filtering`](sql/02_filtering) | Filtering Rows |
| [`sql/03_sorting`](sql/03_sorting) | Sorting, Limiting and Distinct |
| [`sql/04_case_and_null`](sql/04_case_and_null) | New Columns, CASE and NULL |
| [`sql/05_group_by`](sql/05_group_by) | Aggregates and GROUP BY |
| [`sql/06_having`](sql/06_having) | HAVING and Conditional Counts |
| [`sql/07_dates_and_text`](sql/07_dates_and_text) | Dates and Text |
| [`sql/08_inner_joins`](sql/08_inner_joins) | Joining Two Tables |
| [`sql/09_left_joins`](sql/09_left_joins) | Left Joins and Missing Rows |
| [`sql/10_join_traps`](sql/10_join_traps) | Joins That Double Your Numbers |
| [`sql/11_subqueries`](sql/11_subqueries) | Subqueries |
| [`sql/12_ctes`](sql/12_ctes) | CTEs: One Step at a Time |
| [`sql/13_window_rankings`](sql/13_window_rankings) | Window Functions: Ranking |
| [`sql/14_window_totals`](sql/14_window_totals) | Window Functions: Running Totals and Change |
| [`sql/15_create_and_load`](sql/15_create_and_load) | Creating and Loading Tables |
| [`sql/16_dialects`](sql/16_dialects) | PostgreSQL and Reading Slow Queries |

Project: **Why Do Orders Arrive Late?** ([sample solution](projects/why-do-orders-arrive-late))

### Python for Data

| Folder | Lesson |
|---|---|
| [`python/01_values`](python/01_values) | Values, Strings and Conditions |
| [`python/02_lists_and_dicts`](python/02_lists_and_dicts) | Lists, Dictionaries and Loops |
| [`python/03_functions`](python/03_functions) | Functions |
| [`python/04_debugging`](python/04_debugging) | Reading Errors and Debugging |
| [`python/05_files`](python/05_files) | Files and CSV |
| [`python/06_numpy`](python/06_numpy) | NumPy Arrays |
| [`python/07_dataframes`](python/07_dataframes) | Your First DataFrame |
| [`python/08_selecting`](python/08_selecting) | Selecting and Filtering |
| [`python/09_cleaning`](python/09_cleaning) | Cleaning Data |
| [`python/10_groupby`](python/10_groupby) | Grouping and Pivoting |
| [`python/11_merging`](python/11_merging) | Merging DataFrames |
| [`python/12_dates`](python/12_dates) | Dates and Time Series |
| [`python/13_matplotlib`](python/13_matplotlib) | Matplotlib Basics |
| [`python/14_choosing_charts`](python/14_choosing_charts) | Choosing the Right Chart |
| [`python/15_explore`](python/15_explore) | Exploring a Dataset |

Project: **Who Should the Bank Call?** ([sample solution](projects/who-should-the-bank-call))

### Statistics and Dashboards

| Folder | Lesson |
|---|---|
| [`stats/01_averages`](stats/01_averages) | Averages and Spread |
| [`stats/02_distributions`](stats/02_distributions) | Distributions and Outliers |
| [`stats/03_confidence`](stats/03_confidence) | Samples and Confidence Intervals |
| [`stats/04_testing`](stats/04_testing) | Testing a Difference |
| [`stats/05_ab_tests`](stats/05_ab_tests) | Experiments and A/B Tests |
| [`stats/06_correlation`](stats/06_correlation) | Correlation Is Not Cause |
| [`stats/07_metrics`](stats/07_metrics) | Metrics That Matter |
| [`stats/08_cohorts`](stats/08_cohorts) | Cohorts, Retention and Overdue Loans |
| [`stats/09_dax`](stats/09_dax) | DAX Measures |
| [`stats/10_story`](stats/10_story) | Telling the Story |

Project: **The Branch Manager's Dashboard** ([sample solution](projects/loan-branch-dashboard))

### Getting Hired

| Folder | Lesson |
|---|---|
| [`interviews/01_sql_easy`](interviews/01_sql_easy) | SQL Interviews |
| [`interviews/02_sql_medium`](interviews/02_sql_medium) | SQL Interviews |
| [`interviews/03_pandas`](interviews/03_pandas) | Python Interviews |

Project: **Your Own Question** ([planning template](projects/capstone))

## Machine learning

### Machine Learning Basics

| Folder | Lesson |
|---|---|
| [`ml/01_first_model`](ml/01_first_model) | Your First Model |
| [`ml/02_maths`](ml/02_maths) | The Maths You Need |
| [`ml/03_linear_regression`](ml/03_linear_regression) | Linear Regression |
| [`ml/04_train_test`](ml/04_train_test) | Train and Test |
| [`ml/05_errors`](ml/05_errors) | Measuring Error |
| [`ml/06_gradient_descent`](ml/06_gradient_descent) | Gradient Descent |
| [`ml/07_features`](ml/07_features) | Preparing Features |
| [`ml/08_overfitting`](ml/08_overfitting) | Overfitting |

Project: **What Is This House Worth?** ([sample solution](projects/house-prices))

### Models That Decide

| Folder | Lesson |
|---|---|
| [`ml/09_logistic`](ml/09_logistic) | Logistic Regression |
| [`ml/10_precision_recall`](ml/10_precision_recall) | Precision and Recall |
| [`ml/11_threshold`](ml/11_threshold) | Choosing a Cutoff |
| [`ml/12_trees`](ml/12_trees) | Decision Trees |
| [`ml/13_forests`](ml/13_forests) | Forests and Boosting |
| [`ml/14_cross_validation`](ml/14_cross_validation) | Cross-Validation and Tuning |
| [`ml/15_leakage`](ml/15_leakage) | Data Leakage |
| [`ml/16_explaining`](ml/16_explaining) | Explaining a Model |
| [`ml/17_fairness`](ml/17_fairness) | Is the Model Fair? |
| [`ml/18_clustering`](ml/18_clustering) | Clustering: Groups Without Labels |
| [`ml/19_saving`](ml/19_saving) | Saving and Loading a Model |
| [`ml/20_app`](ml/20_app) | Building an App With Streamlit |

Project: **Should We Lend to This Person?** ([sample solution](projects/loan-risk-app))

### Neural Networks

| Folder | Lesson |
|---|---|
| [`nn/01_neuron`](nn/01_neuron) | How a Neuron Works |
| [`nn/02_layers`](nn/02_layers) | Layers and the Forward Pass |
| [`nn/03_backpropagation`](nn/03_backpropagation) | Backpropagation |
| [`nn/04_tensors`](nn/04_tensors) | PyTorch Tensors |
| [`nn/05_training_loop`](nn/05_training_loop) | The Training Loop |
| [`nn/06_training_well`](nn/06_training_well) | Training That Works |
| [`nn/07_convolutions`](nn/07_convolutions) | Images and Convolutions |
| [`nn/08_convnet`](nn/08_convnet) | Convolutional Networks |

Project: **Which Digit Did I Write?** ([sample solution](projects/digit-recognizer))

### Language and Documents

| Folder | Lesson |
|---|---|
| [`llm/01_words`](llm/01_words) | Turning Words Into Numbers |
| [`llm/02_embeddings`](llm/02_embeddings) | Embeddings: Meaning as Numbers |
| [`llm/03_attention`](llm/03_attention) | How Language Models Work |
| [`llm/04_calling`](llm/04_calling) | Calling a Model From Python |
| [`llm/05_prompts`](llm/05_prompts) | Writing Prompts That Work |
| [`llm/06_chunks`](llm/06_chunks) | Splitting Documents |
| [`llm/07_retrieval`](llm/07_retrieval) | Finding the Right Page |
| [`llm/08_testing_search`](llm/08_testing_search) | Testing the Search |
| [`llm/09_sources`](llm/09_sources) | Answers With Sources |

Project: **What Does the Rule Say?** ([sample solution](projects/document-assistant))

### Machine Learning at Work

| Folder | Lesson |
|---|---|
| [`work/01_model_card`](work/01_model_card) | Model Cards |
| [`work/02_drift`](work/02_drift) | Watching a Live Model |
| [`work/03_interview`](work/03_interview) | Machine Learning Interviews |

Project: **Your Own Model** ([planning template](projects/ml-capstone))

## Data and credits

All the data is in [`data`](data), with its sources and licences in [`data/README.md`](data/README.md). The way the exercises are set up is inspired by [The Odin Project](https://www.theodinproject.com). This repository is not affiliated with it.
