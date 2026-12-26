# Development notes, 26 December 2026

OpenAI Codex (gpt-6.3-astra high) assisted with derivations, proof checking, numerical work, writing and figures. [Selected excerpts](actions.jsonl) give twenty timestamped sections of technical tool inputs. Several sections can come from the same action. Unrelated tasks, environment details and full return streams are omitted.

1. Compared the fixed-prior renewal objective with the unknown-distance competitive problem PC-90952. Checked the exponential conjugate prior in Evans and Ray, the gamma-reset model in Radice and the positive approximation machinery in Darrow. We found no treatment of this finite mixture correction there.
2. Converted the mean time to a symmetric positive loss. The better-than-finite continuous mixture furnishes a negative averaged derivative. Compactification works with duration-normalized pairs.
3. Developed the two rate counts. Darrow's Cauchy and cotangent methods motivated the estimates. The derivative extraction for this stochastic objective, its norm with a weight vanishing at zero and the compensation for the reciprocal success probability are detailed in the note.
4. Tested fits using quadrature and a gradient with respect to logarithmic parameters. Continuation beyond four rates gave unreliable stationary points. Kept only reproducible finite witnesses up to four. The trial weights printed by the fit are relative to the first weight.
5. Reviewed positivity, the boundary rates, the error terms and the one-rate derivative separately. Recomputed costs by independent integrals. The analytic proof is offered for review and the logarithmic correction remains unsettled.
