# Numerical fixes

- **Impact.** Compare upstream and proposed results against a trusted reference using identical inputs, dtype and backend. Look for changed tokens, lost gradients, NaNs or other observable errors.
- **Exposure.** Estimate frequency and severity from defaults, real workloads or user reports. Label synthetic cases.
- **Cost.** Do rare inputs impose casts, copies or extra passes on everyone? Measure typical latency and peak memory when material.
- **Contract.** Check tolerances, invariants and maintainer expectations. Rare violations can justify a fix.

Narrow or drop costly changes that show only tiny gains on extreme synthetic inputs.
