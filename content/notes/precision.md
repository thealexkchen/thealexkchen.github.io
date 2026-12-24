# Precision

Yes. Once you start looking at this as a **space**, not just three orphaned ratios, a lot more structure pops out. The confusion matrix is basically a tiny algebraic terrarium for human error.

The most useful vocabulary clusters into a few families.

### 1. The basic counts

Everything starts from:

- **TP**: true positives
- **FP**: false positives
- **FN**: false negatives
- **TN**: true negatives

From there, most metrics are just different ways of slicing the same 2x2 box.

---

### 2. Metrics conditioned on the truth

These ask: given what the world actually is, how did the classifier behave?

- **Sensitivity / Recall / TPR**
- **Specificity / TNR**
- **False Positive Rate (FPR)**
- **False Negative Rate (FNR)**

These are the “how good are you on actual positives vs actual negatives?” family.

---

### 3. Metrics conditioned on the prediction

These ask: given what the model said, how often was it right?

- **Precision / Positive Predictive Value (PPV)**
- **Negative Predictive Value (NPV)**
- **False Discovery Rate (FDR)**
- **False Omission Rate (FOR)**

This is the “when I make a claim, how trustworthy is it?” family.

---

### 4. Symmetry pairs worth remembering

These are the clean pairings:

- **Recall / Sensitivity** ↔ **Specificity**

  positive-class truth vs negative-class truth

- **Precision / PPV** ↔ **NPV**

  positive prediction vs negative prediction

- **FPR** ↔ **FNR**

  the two main error rates conditioned on truth

This helps because people mash together precision and specificity when they are really living in different denominator religions.

---

### 5. F-score family

This is probably the next thing you want.

- **F1 score**
  harmonic mean of precision and recall

Why harmonic mean? Because it punishes imbalance. If precision is 0.99 and recall is 0.10, F1 does not let you pretend everything is fine, which is rude but useful.

More generally:

- **Fβ score**
  weights recall more if , precision more if

```

F_\beta = \frac{(1+\beta^2)PR}{\beta^2 P + R}
```

Useful special cases:

- **F0.5**: precision-heavy
- **F1**: balanced
- **F2**: recall-heavy

So F-scores are for when you care about the **positive class** and want one number that summarizes the precision-recall tradeoff.

---

### 6. Class imbalance and base rates

This is where people get tricked.

- **Prevalence / base rate**

If positives are rare, you can have:

- high specificity
- high accuracy
- terrible precision

because the model mostly sees negatives and gets to look competent by loafing around.

This is why:

- **precision** depends strongly on prevalence
- **recall/specificity** do not depend on prevalence in the same way

That distinction matters a lot in medicine, anomaly detection, spam, fraud, search, and every other domain where the interesting cases are scarce because reality enjoys being annoying.

---

### 7. Accuracy-like aggregate metrics

These compress the matrix into one score.

- **Accuracy**

Usually overrated when classes are imbalanced.

- **Balanced Accuracy**

Much better when positives are rare.

- **Error rate**

---

### 8. Correlation-style or “whole matrix” metrics

These try to use all four cells more symmetrically.

- **Matthews Correlation Coefficient (MCC)**
  One of the best single-number summaries for binary classification, especially under imbalance.

```

\mathrm{MCC} =
\frac{TP \cdot TN - FP \cdot FN}
{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}
```

It behaves like a correlation:

- 1 = perfect
- 0 = random-ish
- 1 = perfectly wrong
- **Cohen’s kappa**

  agreement beyond chance

Good when you care about correcting for expected agreement.

---

### 9. Set overlap metrics

These are useful if you think of prediction as selecting a set.

- **Jaccard / IoU**
- **Dice coefficient**

For binary labels, **F1 and Dice are the same formula**. Another little gift from the gods of redundant terminology.

---

### 10. Signal detection theory language

This is a very useful neighboring framework.

- **Hit rate** = recall / sensitivity
- **Miss rate** = FNR
- **False alarm rate** = FPR
- **Correct rejection rate** = specificity

And then the more psychologically interesting terms:

- **d′ (d-prime)**

  separation between signal and noise distributions

  “how discriminable are the classes?”

- **criterion / bias / threshold**

  how liberal or conservative the decision rule is

This matters because two classifiers can have the same discriminability but different thresholds:

- one calls too many things positive
- one calls too few

That is often the real geometry hiding behind the metrics.

---

### 11. Curve-based views

Instead of one threshold, vary the threshold and see the whole tradeoff surface.

- **ROC curve**: TPR vs FPR
- **AUC-ROC**: area under ROC
- **PR curve**: precision vs recall
- **Average Precision / PR-AUC**

Rule of thumb:

- **ROC/AUC** is useful generally
- **PR-AUC** is often more informative when positives are rare

Because in rare-event settings, ROC can look deceptively good while precision quietly dies in a ditch.

---

### 12. Calibration and probability quality

If the model outputs probabilities, not just labels, you care about more than thresholded confusion matrices.

- **Calibration**

  when the model says 0.8, does that happen about 80% of the time?

- **Brier score**
- **Log loss / cross-entropy**
- **Reliability diagram**

These measure whether predicted probabilities mean what they claim, not just whether labels are right after thresholding.

That is a different axis from precision/recall. A classifier can rank well but be badly calibrated, or be calibrated yet weakly discriminative.

---

### 13. Decision / utility language

Once you stop pretending errors are morally identical, you get:

- **cost-sensitive classification**
- **utility**
- **expected loss**
- **decision threshold**
- **false positive cost**
- **false negative cost**

This is often the real problem.

Screening cancer? Missing positives is costly.

Spam filtering? False positives may be worse if you bury important email.

Moderation? Depends whether you fear over-censorship or under-enforcement. Civilization continues by arguing about thresholds.

---

### 14. A few especially elegant composite concepts

These are less commonly taught but very nice.

- **Youden’s J / Informedness**

Measures how informed the classifier is over random guessing.

- **Markedness**

Prediction-conditioned analogue of informedness.

These two form a lovely symmetry:

- **Informedness**: truth-conditioned competence
- **Markedness**: prediction-conditioned trustworthiness

That might be close to the “more granular structure” you’re after.

---

### 15. If you want a map of the whole territory

A very compact way to organize the space is:

#### A. By denominator

- actual positives → recall
- actual negatives → specificity
- predicted positives → precision
- predicted negatives → NPV
- total population → accuracy / prevalence / error rate

#### B. By polarity

- positive-class metrics
- negative-class metrics

#### C. By purpose

- detection quality → recall, specificity
- trustworthiness of outputs → precision, NPV
- tradeoff summary → F-score, balanced accuracy, MCC
- ranking quality across thresholds → ROC-AUC, PR-AUC
- probability quality → calibration, log loss, Brier
- decision relevance → expected utility / cost

That is the real latent geometry.

---

### 16. About “facilitative”

“Facilitative” is not a standard metric name here, at least not in mainstream classification/statistics language.

Nearby words that might be what you’re gesturing toward:

- **informativeness**
- **diagnosticity**
- **selectivity**
- **discriminability**
- **utility**
- **informedness**
- **markedness**
- **calibration**
- **lift**
- **gain**

If you were reaching for a term meaning “how much a positive prediction actually helps me act,” then **precision**, **likelihood ratios**, **lift**, or **utility** may be the better handles, depending on context.

---

### 17. The most conceptually useful next terms

If you want the smallest set that really opens up the space, I’d learn these next:

- **TPR / FPR**
- **PPV / NPV**
- **FDR**
- **balanced accuracy**
- **Fβ**
- **MCC**
- **ROC vs PR curves**
- **prevalence**
- **calibration**
- **Youden’s J / informedness**

That gives you not just the metrics, but the structure of the metric-space.

Here’s the condensed moral:

- **Rows and columns** give you most of the first-order metrics
- **threshold movement** gives you curves and tradeoffs
- **base rates** distort prediction-conditioned metrics
- **costs** determine which tradeoff you should actually want
- **calibration** is orthogonal to discrimination

Which is to say: the confusion matrix is not just a table. It is a coordinate chart for different kinds of epistemic failure, which is annoyingly beautiful for such a small rectangle.

I can also turn this into a single compact “metric atlas” table with formula, intuition, denominator, and when to use each.
