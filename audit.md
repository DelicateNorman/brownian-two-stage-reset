# Checks and limitations

## Model boundaries

The target persists through failed attempts. Renewing the target instead would put an average inside the ratio. Allowing arbitrary clocks would include an exponential of rate one from the start. Drawing two different rates within an attempt would change its survival function.

- The tail case s_min = 2 has a logarithmically divergent mean. The successful-attempt probability has an extra factor x compared with a single exponential. Keeping only exponential orders misses the equality case.
- With the normalization by a_s(1), s→0 gives a limiting numerator x and s→∞ gives 1. In both cases the denominator tends to zero. Discarding a positive mass at either boundary strictly improves the limiting cost if any interior atom remains.
- Cross-check of the directional derivative uses the multiplier G/(G+h g_s) on both terms. Their limits can be handled separately since the positive term is integrable. The negative term need not have finite integral.
- For one rate the convexity argument includes both k = 2 and the reciprocal factor 1/(1+z/2). For k ≥ 2 the second derivative of z^k/(1+z/2) is z^(k−2)/(1+z/2)^3 times a polynomial with coefficients k(k−1), k(k−2), (k−1)(k−2)/4. The single-rate minimizer is interior by compactification and finiteness.

## Matching counts

The derivative estimate in Section 4 uses a Taylor polynomial centered at the point being tested, so its second derivative there has no truncation error. A uniform bound only on a real segment would not suffice. The complex bound relies on positivity of the weights before normalizing the success function. The rank argument uses samples of U''(z)/z, which remove the factor linear in z. Multiplication on both sides by x_i² gives the exponent 3 in the Cauchy inverse. The unit-mass comparison for the logarithmic interaction uses the neighbor closer to the test point on each side and an integrable singularity.

In the construction, the endpoint node is kept to control the inverse success probability at arbitrarily distant targets. On the horizontal edges of the high-rate contour the loss in the exponential estimate is at most exp(2/π), since d = π/2−1/D. On either vertical edge, the real phase remains within 3/8 of a half integer. A rectangular contour with integer real endpoints would cross poles. Positivity of all real weights is needed. The continuous cutoff splits the integral before the two rules are truncated.

Both counts have errors of order D log D with D proportional to √M. These are precisely large enough to affect the open logarithmic coefficient. A count with an uncontrolled error of this size cannot establish the limit.

## Independent numerical checks

For variance 2t the substitution u = x/(2√t) turns the free hitting time density into 2 exp(−u²)/√π on u > 0. The conditional mean used time at a given hitting time t is the integral of the clock survival function up to t. The independent program directly integrates these two quantities and checks 20 cases. Its loss integral uses two positive coordinates x and y−x and tests orders 32 and 64. The finite domain and floating-point rounding make this a diagnostic.

The certified computation uses the one-dimensional renewal ratio and a separate analytic tail bound. All complex functions in its integral are meromorphic and division by a ball containing zero yields a nonfinite enclosure. The finite-domain integration is split into eight subintervals. The one-rate calculation uses the exponential integral with positive real arguments and bisection on the derivative. No fit is used inside these validations.
