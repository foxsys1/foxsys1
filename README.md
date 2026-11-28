<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img src="assets/header-light.svg" alt="Muhammad Arifudin Yazid Ata — moving from interfaces to machine learning" width="100%">
</picture>

I came in through the interface side — TypeScript, Next.js, Flutter — and I'm now
working on the half that decides whether the thing is actually right: datasets,
features, and models that are honest about how well they generalise.

Information Engineering at UGM, Yogyakarta.

**Portfolio** → [portofolio-blue-rho-28.vercel.app](https://portofolio-blue-rho-28.vercel.app)
**Email** → [yazidata6@gmail.com](mailto:yazidata6@gmail.com)

## Selected work

| № | Repository | What it is |
| --- | --- | --- |
| 01 | [`chess_analysis`](https://github.com/foxsys1/chess_analysis) | My own dataset built from Lichess games, then outcome prediction. Accuracy rises 0.661 → 0.712 as the training set grows 3.8k → 38k rows; a logistic model on move-20 features reaches 0.749 at log loss 0.51. |
| 02 | [`ames_housing_dataset`](https://github.com/foxsys1/ames_housing_dataset) | Ames sale prices through a scikit-learn pipeline, `log1p` target, RMSLE. Cross-validated: CatBoost 0.114, ridge 0.118, LightGBM 0.126. Treating nulls as "meaningfully absent" bought ~1%. |
| 03 | [`titanic_dataset`](https://github.com/foxsys1/titanic_dataset) | Kaggle Titanic, worked by hand: a custom sklearn transformer that encodes survival rate per ticket, per-model hyperparameter search against a dummy baseline, then a blend of the best of each family. |
| 04 | [`hackathon-frontend`](https://github.com/foxsys1/hackathon-frontend) | KosCheck — rental-fraud screening built in 36 hours for the GDGOC UGM hackathon. Flutter, Dart. The interface work I started from. |

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com/?user=foxsys1&background=0d1117&border=2b2a24&stroke=2b2a24&ring=e0683f&fire=e0683f&currStreakNum=f7f5ef&sideNums=f7f5ef&currStreakLabel=e0683f&sideLabels=c5c1b2&dates=9a9686&border_radius=0">
  <img src="https://streak-stats.demolab.com/?user=foxsys1&background=f7f5ef&border=ddd8c9&stroke=ddd8c9&ring=a63615&fire=a63615&currStreakNum=17160f&sideNums=17160f&currStreakLabel=a63615&sideLabels=45433b&dates=57544a&border_radius=0" alt="Contribution streak" width="495">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api/top-langs/?username=foxsys1&layout=compact&langs_count=8&bg_color=0d1117&title_color=f7f5ef&text_color=c5c1b2&border_color=2b2a24&border_radius=0&card_width=495">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=foxsys1&layout=compact&langs_count=8&bg_color=f7f5ef&title_color=17160f&text_color=45433b&border_color=ddd8c9&border_radius=0&card_width=495" alt="Most used languages" width="495">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/foxsys1/foxsys1/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/foxsys1/foxsys1/output/snake.svg" alt="A snake eating the contribution graph" width="100%">
</picture>

## Tools

**Models** — Python, pandas, NumPy, scikit-learn, CatBoost, XGBoost, LightGBM, Jupyter.

**Interfaces** — TypeScript, Next.js, React, Tailwind, Flutter, Dart.

**Also** — Go, PostgreSQL, Git.

No percentages — these are things I have shipped something with.

---

<sub>Header drawn by hand as an SVG; the snake is regenerated daily by
<a href="https://github.com/Platane/snk">Platane/snk</a>.</sub>
