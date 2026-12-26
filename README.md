# Brownian search with a two-stage reset clock

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers.

[Research note](proof.pdf) · [Source](proof.tex) · [Rate laws and success errors](search.png)

For a fixed exponentially distributed target, what does a finite choice of reset rates cost? Each attempt draws a rate and resets after two events of a Poisson process at that rate. The note gives a proposed proof that the minimum excess search time behaves as exp(−2π√(6M) + O(log M)) for M available rates. The coefficient of log M and its existence are open.

## Checks

Run `sh run.sh` with Python 3.12 and assertions enabled. Compare with [output.txt](output.txt). Tested with Python 3.12.3, python-flint 0.9.0, NumPy 2.5.5 and SciPy 1.18.1.

- [verify.py](verify.py) uses 192-bit ball arithmetic for a unique single-rate optimum and for trial mixtures of two, three and four rates.
- [direct.py](direct.py) uses the free hitting time density to recover the one-attempt formulas. It checks all four cost gaps using symmetric two-dimensional integration.
- [controls.py](controls.py) rejects 64 invalid inputs and six structurally valid mixtures which miss the required cost thresholds.
- [fit.py](fit.py) records the exploratory fit through M = 4. Floating-point fitting serves only to select the trials. Its last digits may vary by platform.

Run `python3 -B figure.py` with Matplotlib 3.11.2 to regenerate the figure. To compile the PDF run `latexmk -pdf proof.tex` with TeX Live and newtx.

## Trial certificates

Run `python3 -B verify.py trial.json`. The input has exactly three keys "2", "3", "4", one per budget. Each value is the corresponding number of integer pairs [sqrt(rate), weight] in units of 10^(-8). Integers must lie between 1 and 10^9 inclusive. Rate parameters must increase strictly, starting below 2 in physical square-root units. The first weight is 1 in those scaled units, encoded as 100000000. Divide weights by their sum to sample a probability law.

The verifier accepts trials for which the enclosures for J−1 lie strictly between zero and the respective thresholds 0.000060, 0.0000015 and 0.000000055 with radius below 10^(-28). Tight interval tests can fail inconclusively. The checks certify achievable costs. Optimality beyond one rate and the asymptotic claims require separate arguments.

[Audit](audit.md) · [Development](log.md) · [Selected technical excerpts](actions.jsonl)
