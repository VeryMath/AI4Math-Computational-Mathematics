# Certified computation

With Lean 4 available, run `lean examples/SqrtTwo.lean` from this directory.
The file checks 1414213² < 2 × 1000000² < 1414214² and excludes any natural
number whose square equals the middle term. Both declarations report their axioms.
Only this integer certificate has a Lean proof. The real-root argument below also uses continuity and monotonicity.

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Starting from 1.414214, give a rational interval of width at most 10⁻⁶ and certify that it contains exactly one root of x²−2 on the positive branch.

The [statement](examples/sqrt2.json) fixes descending coefficients, a permitted domain and a maximum width. The independent [witness](examples/interval.json) supplies only endpoints. Use strings for all rational numbers. Run in this package with Python 3.10+ and the standard library.

```bash
python3 scripts/verify.py examples/sqrt2.json examples/interval.json
python3 scripts/enclose.py 2 --digits 6 | python3 scripts/verify.py examples/sqrt2.json -
```

The endpoints are 1414213/10⁶ and 1414214/10⁶. Squaring their numerators gives
1999998409369 < 2×10¹² < 2000001237796. Continuity gives existence. Since 2x is positive throughout, the root is unique there. The midpoint 2828427/2000000 has absolute error at most 1/2000000.

The generator uses integer square roots. The verifier recomputes endpoint signs and an enclosure of the derivative by rational interval Horner evaluation, without invoking the generator. It proves uniqueness inside the supplied interval only. The external domain prevents selecting the negative root. Reducing the requested width to 10⁻⁷ rejects this witness. For x³ on [−1,1] the derivative enclosure contains zero, so this method leaves uniqueness open even though the root is unique.
