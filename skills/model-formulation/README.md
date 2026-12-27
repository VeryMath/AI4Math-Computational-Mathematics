# From observations to a mathematical model

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md) · [Model sheet](assets/model.md)

> Given the entire trace x′=−(a+b)x, x(0)=1, can we recover the individual positive rates? Specify a measurement that would decide this.

Let x be a measured amount, t time, a and b positive inverse times, and r a known dimensionless multiplier. Assume no inflow and two outflows ax and rbx in amount per time. The balance x′=−(a+rb)x with known x₀>0 gives x=x₀exp(−(a+rb)t). This stays positive, and the amount plus cumulative outflow equals x₀. The ideal sensor reads x(t). With additive error it reads x(t)+η(t).

For t>0, exact observations identify λ=−log(x(t)/x₀)/t=a+rb. At r=1, (1,2) and (2,1) produce identical traces. A single mechanism with rate 3 is also indistinguishable. Repeated times leave the two sensitivity columns equal.

An extra measurement of ax at a known nonzero x identifies a and then b for r=1. Alternatively, change only r while holding a,b fixed. A constant single rate predicts unchanged λ. The two-channel model predicts λ₂−λ₁=(r₂−r₁)b. For r₁≠r₂ recover b=(λ₂−λ₁)/(r₂−r₁), a=λ₁−r₁b. An uncalibrated change to both channels invalidates this inverse.

Use Python 3.10+ and SymPy 1.12+ in this package. The rates below are exact consequences of (a,b)=(1,2), with no sensor data or fit. The last value after `--rates` is ax/x when `--flux` is used.

```bash
python3 scripts/decay.py --conditions 1 1 --rates 3 3
python3 scripts/decay.py --conditions 1 --flux --rates 3 1
python3 scripts/decay.py --conditions 1 3 --rates 3 7 --epsilon 1/100
python3 scripts/decay.py --conditions 1 101/100 --epsilon 1/100
```

The first design has rank one. The next two recover (1,2). If each transformed rate has absolute error ≤ε, the two-row inverse gives |Δb|≤2ε/|r₂−r₁|. At ε=0.01 the bound changes from 0.01 to 2 in the last two commands. For additional rows the script uses the widest separation and checks all supplied exact rates for consistency. An amount error enters the logarithm and cannot be used directly as ε. Zero or censored sensor readings need a separate observation model.
