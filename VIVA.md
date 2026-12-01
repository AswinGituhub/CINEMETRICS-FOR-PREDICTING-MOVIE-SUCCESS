# MSc Computer Science Viva Voce Examination Reference Guide

## Project: CINEMETRICS FOR PREDICTING MOVIE SUCCESS

---

### Q1: Why this project?
**Answer**: Film production involves high financial risk with budgets frequently exceeding tens or hundreds of millions of dollars. Traditional decision-making heavily relies on executive intuition. CINEMETRICS provides an objective, data-driven decision-support system to estimate theatrical commercial success before greenlighting or releasing a movie.

---

### Q2: Why movie success prediction before release?
**Answer**: Post-release models rely on early box office numbers, critic reviews, or viewer ratings. While accurate, post-release predictions occur too late to influence budget allocation, production design, or pre-release distribution strategy. Pre-release prediction enables proactive risk management during early project planning.

---

### Q3: Why Random Forest Classifier as the primary algorithm?
**Answer**: Random Forest is an ensemble of decision trees operating via bagging (bootstrap aggregation) and random feature selection. It is ideal for movie datasets because:
1. It non-linearly models complex interactions (e.g., high budget + specific genre + release window).
2. It handles mixed data types (numerical budget/runtime + categorical genres/seasons) without requiring linear normality.
3. It exhibits high robustness against overfitting and provides Gini-impurity feature importance interpretations.

---

### Q4: Why Classification instead of Regression?
**Answer**: Precise revenue prediction is prone to extreme outliers (mega-blockbusters like *Avatar* or *Avengers*). For executive decision-making, the primary question is binary: *"Will this film achieve commercial breakeven and profitability ($\text{ROI} \ge 2.0\times$)?"* Classification provides clear decision boundaries and calibrated probability estimates.

---

### Q5: How is commercial "success" defined in this project?
**Answer**: A movie is classified as `success = 1` if its Box Office Revenue $\ge 2.0 \times$ Production Budget ($\text{ROI} \ge 2.0$). In film economics, theaters/exhibitors retain approximately 50% of ticket sales, and marketing/P&A costs often match the production budget. Thus, grossing 2x the production budget represents standard commercial breakeven.

---

### Q6: What is Data Leakage and how did you prevent it?
**Answer**: Data leakage occurs when information unavailable at prediction time is inadvertently included in model features. We performed an explicit Data Leakage Audit:
- **Excluded**: Box office revenue, TMDb user ratings (`vote_average`), vote counts (`vote_count`), popularity scores (`popularity`), and post-release status.
- **Allowed**: Production budget, primary genre, genre count, release date attributes (year, month, season, day of week), runtime, major studio indicator, count of production partners, count of keywords, and language.

---

### Q7: What is Feature Engineering in your pipeline?
**Answer**: Raw attributes were transformed into domain-specific features:
- **JSON Parsing**: Extracted top `primary_genre` and partner counts from JSON arrays.
- **Temporal Decomposition**: Extracted `release_season` (Winter, Spring, Summer, Fall) and `release_quarter`.
- **Domain Bins**: Categorized numerical budget into standard industry tiers (Micro, Low, Mid, High, Blockbuster).
- **Studio Indicator**: Tagged major studio backing (e.g., Warner Bros, Disney, Universal).

---

### Q8: How did you handle train/test splitting and class imbalance?
**Answer**: Data was split 80% training / 20% testing using `StratifiedKFold` logic to preserve the 56.65% class ratio across both splits. Random Forest class weights were set to `balanced` (`class_weight='balanced'`) to penalize minority misclassifications proportionally.

---

### Q9: Explain Accuracy vs Precision vs Recall vs F1-Score in your evaluation.
**Answer**:
- **Accuracy (61.55%)**: Overall fraction of correct predictions across both classes.
- **Precision (66.11%)**: Of movies predicted as successful, 66.11% were actually successful. Minimizes false positive financial bets.
- **Recall / Sensitivity (65.92%)**: Of all truly successful movies, the model correctly identified 65.92%. Minimizes missed commercial opportunities.
- **F1-Score (66.01%)**: Harmonic mean of Precision and Recall ($2 \cdot \frac{P \cdot R}{P + R}$).

---

### Q10: What is ROC-AUC?
**Answer**: Receiver Operating Characteristic (ROC) plots True Positive Rate vs False Positive Rate across all probability thresholds. The Area Under the Curve (ROC-AUC = 0.6546) measures the model's ability to rank a randomly chosen successful movie higher than an unsuccessful one.

---

### Q11: How do you interpret Random Forest Feature Importance?
**Answer**: Feature importance measures the total decrease in Gini impurity brought by a feature across all trees. In our model, **Number of Keywords**, **Production Budget**, **Release Year**, **Runtime**, and **Number of Production Companies** ranked highest. Importantly, feature importances denote **predictive correlation within the model**, not direct physical causation.

---

### Q12: Why Streamlit for the user dashboard?
**Answer**: Streamlit enables rapid, pythonic web dashboard creation with reactive UI components, seamless integration with Scikit-Learn pipelines, interactive forms, and real-time probability meters.

---

### Q13: What are the main limitations of this system?
**Answer**:
1. **Unpredictable External Events**: Scandals, pandemic disruptions, or unexpected competing film releases cannot be predicted from pre-release tabular metadata.
2. **Undisclosed Marketing Spend**: P&A (Prints and Advertising) expenses are omitted from public TMDb records.
3. **Evolving Audience Habits**: Streaming window shifts modify theatrical revenue dynamics.
