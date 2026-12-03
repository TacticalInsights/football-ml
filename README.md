# Machine learning with football: a free Python course

Learn machine learning with real football (soccer) data. These are the 12 Python notebooks for the free course **[Machine learning with football](https://tactical-insights.com/machine-learning)** on Tactical Insights. Each one runs in Google Colab with no installs.

The course follows Google's Machine Learning Crash Course, but every idea is shown on this season's Premier League, LaLiga, Serie A, Bundesliga, Ligue 1, Primeira Liga and Champions League data instead of house prices. You start with linear regression on the league table and logistic regression on match results, then work up to classification, overfitting, neural networks, embeddings, language models and fairness. The explanations, interactive boards and quizzes live on the site. This repo holds the code, ready to run.

▶ **Watch the course:** short videos on the ideas and the code are in the [Machine learning with football playlist](https://www.youtube.com/playlist?list=PLHyWSKLMiHn8) on YouTube.

## How to run

- **In the browser:** press an *Open in Colab* badge below. Nothing to install.
- **On your machine:** you need Python 3 and nothing else. Every script uses only the standard library.

```
git clone https://github.com/TacticalInsights/football-ml.git
cd football-ml
jupyter notebook notebooks
```

Each script downloads live data (tables, results, player stats) from the [Tactical Insights API](https://tactical-insights.com). Every finished match changes the data, so your numbers won't match the example output on the site exactly. Set `LEAGUE` at the top of a script to switch leagues: 1 Premier League, 2 LaLiga, 3 Serie A, 4 Bundesliga, 5 Champions League, 6 Ligue 1, 7 Primeira Liga.

## Chapters

| # | Chapter | Code | Run |
|---|---------|------|-----|
| 2 | [Linear regression](https://tactical-insights.com/machine-learning/linear-regression) | [notebook](notebooks/02-linear-regression.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/02-linear-regression.ipynb) |
| 3 | [Logistic regression](https://tactical-insights.com/machine-learning/logistic-regression) | [notebook](notebooks/03-logistic-regression.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/03-logistic-regression.ipynb) |
| 4 | [Classification](https://tactical-insights.com/machine-learning/classification) | [notebook](notebooks/04-classification.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/04-classification.ipynb) |
| 5 | [Working with numerical data](https://tactical-insights.com/machine-learning/numerical-data) | [notebook](notebooks/05-numerical-data.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/05-numerical-data.ipynb) |
| 6 | [Working with categorical data](https://tactical-insights.com/machine-learning/categorical-data) | [notebook](notebooks/06-categorical-data.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/06-categorical-data.ipynb) |
| 7 | [Datasets, generalization and overfitting](https://tactical-insights.com/machine-learning/overfitting) | [notebook](notebooks/07-overfitting.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/07-overfitting.ipynb) |
| 8 | [Neural networks](https://tactical-insights.com/machine-learning/neural-networks) | [notebook](notebooks/08-neural-networks.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/08-neural-networks.ipynb) |
| 9 | [Embeddings](https://tactical-insights.com/machine-learning/embeddings) | [notebook](notebooks/09-embeddings.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/09-embeddings.ipynb) |
| 10 | [Introduction to large language models](https://tactical-insights.com/machine-learning/llm) | [notebook](notebooks/10-llm.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/10-llm.ipynb) |
| 11 | [Production ML systems](https://tactical-insights.com/machine-learning/production-ml-systems) | [notebook](notebooks/11-production-ml-systems.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/11-production-ml-systems.ipynb) |
| 12 | [AutoML](https://tactical-insights.com/machine-learning/automl) | [notebook](notebooks/12-automl.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/12-automl.ipynb) |
| 13 | [Fairness](https://tactical-insights.com/machine-learning/fairness) | [notebook](notebooks/13-fairness.ipynb) | [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TacticalInsights/football-ml/blob/main/notebooks/13-fairness.ipynb) |

Chapter 1, the introduction, has no code. Start with [the course page](https://tactical-insights.com/machine-learning/intro-to-ml).

## Updating

The notebooks are generated from the scripts on the site, so the two never drift apart:

```
python build.py --site path/to/frontend/src/app --repo TacticalInsights/football-ml
```
