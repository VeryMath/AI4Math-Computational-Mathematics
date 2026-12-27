# Paired outcomes

Use one UTF-8 CSV row per measured pair. Required columns in order are
`unit,observation,baseline,candidate`. Use stable unit IDs and repeat IDs unique
within unit. Supply both finite numeric outcomes on the same scale. Keep a
separate enrollment or case roster to identify entirely absent rows. Compare
that roster before computation. Incomplete pairs and duplicate IDs stop the
checker. A failure code encoded as a number still requires an explicit policy.

The checker averages candidate minus baseline over observed repeats within
unit and then equally across units, retaining exact rational differences.
Use this only if those averages answer the question. Where timing or repeat
count is informative, report that limitation and specify a suitable longitudinal
or cluster analysis. One unit gives no leave-one-unit-out estimate.

Select `--design tuning` after any outcome-guided selection on these cases.
Use `unverified` if independence, sampling or selection is uncertain. For both
modes all reported binomial quantities describe a hypothetical reference model
only. Select `iid-paired` only with documented independent, identically sampled
unit pairs and an analysis fixed before using these data. This flag records
the declaration and does not establish it.

The sign calculation conditions on non-tied unit means. Under independent
identically distributed pairs the number improving, given that denominator,
is binomial. The exact two-sided test uses probability 1/2 under its null.
The equal-tailed Clopper–Pearson interval targets the corresponding conditional
probability. All ties leave the reference undefined. Ties still enter the mean.
Use `--confidence` to change the confidence level. A selected or dependent
sample does not inherit the nominal coverage.
