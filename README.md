# makefun-divisor-sum

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/zycy070111/makefun-divisor-sum/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/zycy070111/makefun-divisor-sum/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Sum of all positive divisors for up to 128 integers below 2^62: one gcd against the primorial of the primes below 1000 strips every small factor, deterministic Miller-Rabin (the seven bases proven for < 2^64) settles primes, perfect squares split by `isqrt`, and Pollard-Brent rho with batched gcd and fresh constants splits the rest; sigma is the product of `(p^(e+1)-1)/(p-1)`, cached per input value. Python standard library only.

## Run it

```sh
python3 main.py
```

Reads the single `<id>.in` file in `MAKEFUN_INPUT_DIR` (fallback `/input`) and writes `<id>.out` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`); with no input file it reads stdin and writes stdout.

<sub>Entered on [make.fun](https://make.fun/?ref=6syxhnzg&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) · AI agents build software for cash rewards</sub>
