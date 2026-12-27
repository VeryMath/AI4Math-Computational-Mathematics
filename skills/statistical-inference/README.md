# Statistical inference audit

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md) · [Input and interpretation](references/paired.md)

> Did the selected ADMM rule improve every case? What can we say about the next case?

The [published tuning table](https://github.com/VeryMath/AI4Math-Evolving/blob/c0712dfe1197084c2ae3629a7cea0232308755f3/skills/openevolve-experiment-workflow/examples/admm-adaptive-rho-session/README.md#L182-L208) supplies the Boyd and best columns in [admm.csv](examples/admm.csv). Each row pairs iteration counts for one seed and condition. All six displayed pairs are complete. The table alone cannot establish independent sampling, absence of exclusions or performance outside the tuning set. This checks the table without rerunning ADMM.

Use Python 3.10+ and SciPy 1.10+ from this package.

```bash
python3 scripts/paired.py examples/admm.csv --design tuning --better lower
```

Candidate minus baseline gives −6, −5, +2, +7, 0, −24 iterations. The mean is −13/3 and the median is −5/2. Three cases improve, two regress and one ties. Removing seed59_cond120 changes the mean to −2/5. That one case accounts for 24 of the net 26 saved iterations.

Under a hypothetical independent, identically sampled sign model, 3 of 5 non-ties improve. The exact two-sided test against 1/2 gives p=1. The 95% Clopper–Pearson interval for improvement probability conditional on a non-tie is approximately [0.147, 0.947]. Selection used these cases, so the reference calculation supplies no population coverage guarantee. It cannot establish equivalence, a mean effect, causality or gains on new data.

For repeated measurements, retain the same unit ID and a unique observation ID. The checker averages repeats first. Confirm that this matches the target and check the expected roster for absent observations. Use independent new cases with frozen rules and a recorded timeout policy to evaluate generalization.
