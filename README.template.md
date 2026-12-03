# Machine learning with football: a free Python course

Learn machine learning with real football (soccer) data. These are the 12 Python notebooks for the free course **[Machine learning with football](https://tactical-insights.com/machine-learning)** on Tactical Insights. Each one runs in Google Colab with no installs.

The course follows Google's Machine Learning Crash Course, but every idea is shown on this season's Premier League, LaLiga, Serie A, Bundesliga, Ligue 1, Primeira Liga and Champions League data instead of house prices. You start with linear regression on the league table and logistic regression on match results, then work up to classification, overfitting, neural networks, embeddings, language models and fairness. The explanations, interactive boards and quizzes live on the site. This repo holds the code, ready to run.

▶ **Watch the course:** short videos on the ideas and the code are in the [Machine learning with football playlist](https://www.youtube.com/playlist?list=PLHyWSKLMiHn8) on YouTube.

## How to run

- **In the browser:** press an *Open in Colab* badge below. Nothing to install.
- **On your machine:** you need Python 3 and nothing else. Every script uses only the standard library.

```
git clone https://github.com/{{REPO}}.git
cd football-ml
jupyter notebook notebooks
```

Each script downloads live data (tables, results, player stats) from the [Tactical Insights API](https://tactical-insights.com). Every finished match changes the data, so your numbers won't match the example output on the site exactly. Set `LEAGUE` at the top of a script to switch leagues: 1 Premier League, 2 LaLiga, 3 Serie A, 4 Bundesliga, 5 Champions League, 6 Ligue 1, 7 Primeira Liga.

## Chapters

| # | Chapter | Code | Run |
|---|---------|------|-----|
{{TABLE}}

Chapter 1, the introduction, has no code. Start with [the course page](https://tactical-insights.com/machine-learning/intro-to-ml).

## Updating

The notebooks are generated from the scripts on the site, so the two never drift apart:

```
python build.py --site path/to/frontend/src/app --repo {{REPO}}
```
