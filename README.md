# `sh-fraction-tools` — Structural Hardness Fraction & Bridge-Gradient Security Engineering

[![DOI](https://zenodo.org)]([https://doi.org/10.5281/zenodo.25694274])

Reference implementation and defensive engineering toolkit accompanying the paper:  
**"The Structural Hardness Fraction: Algorithmic Information, Context-Bounded Learning, and the Practical P vs. NP Gap"**  
**Full Preprint (Zenodo):**https://doi.org/10.5281/zenodo.25694274

---

## Core Thesis: The Zero-Context, Zero-Gradient Hard-Core Principle

Worst-case NP-hardness only protects **isolated, unguided mathematical cores** (c = ∅, \(\nabla_V B = 0\)). Whenever deployed software or hardware leaks auxiliary context c (timing, power traces, electromagnetic emissions, compiler idioms) or intermediate verifier feedback \(\nabla_V B > 0\) (verbose errors, partial oracle responses), learned Minimum Description Length (MDL) compressors can build polynomial-time structural bridges without breaking the underlying cryptographic mathematics.

* **Ideal Post-Quantum Lattices (Pure Module-LWE, μ ≈ 0.99):** Masked by Gaussian/binomial noise with zero auxiliary context (c = ∅) and zero intermediate gradient (\(\nabla_V B = 0\)), remaining anchored on the intractable hard core.
* **Deployed Implementations (μ ≈ 0.25--0.43):** Hardware telemetry and non-constant-time execution create deterministic mutual information \(I^T(w : c \mid x) > 0\), exposing a compressible bridge to AI-driven cryptanalysis.

## Bridge-Gradient Security Engineering (BGSE)

1. **Context-Channel Minimization (\(I^T(w : c \mid x) \to 0\)):** Audit implementations with neural mutual-information estimators over timing, power, and EM traces; enforce constant-time execution and masking until leakage drops below the noise floor.
2. **Gradient Starvation (\(\nabla_V B(s_i) \to 0\)):** Eliminate partial oracle responses (padding errors, differential timing, intermediate state leaks) so an attacker's solver receives zero intermediate gradient signal (γ → 0).
3. **Defensive Formal Verification (μ ≈ 0.14):** Use high-modularity proof swarms (e.g., Lean 4 / Rocq) defensively to machine-verify constant-time invariants before deployment.

## Quickstart (`sh_fraction_tools.py`)

Zero external dependencies (Python 3.10+ standard library only):

```python
from sh_fraction_tools import sh_fraction, effective_reach_trajectory, extract_tau_skeleton, forecast_domain

# 1. Compute Structural Hardness Fraction (sh-Fraction) mu(Pi)
print("sh-Fraction:", sh_fraction(soph_ext=9.0, soph_recovered=7.2))

# 2. Simulate recursive polynomial reach across Cycles 0..7 (Theorem 2)
print("High modularity (gamma=0.9):", effective_reach_trajectory(gamma=0.9))
print("Frustrated core (gamma=0.2):", effective_reach_trajectory(gamma=0.2))

# 3. Extract human-intelligible tau-Skeleton from a long derivation (Corollary 2)
stages = ["Formalize", "Behrend", "Iwasawa", "Rallis", "Theta-Lift", "Strip", "MDL"]
grads = [0.18, 0.88, 0.62, 0.35, 0.96, 0.42, 0.12]
print("tau-Skeleton:", extract_tau_skeleton(stages, grads, tau=0.45))

# 4. Forecast domain tractability (s_ext, gamma_10, c_ctx on 0-10 scale)
print("Side-channel risk:", forecast_domain(s_ext=7.5, gamma_10=7.5, c_ctx=8.0))
print("Ideal ML-KEM core:", forecast_domain(s_ext=3.0, gamma_10=1.0, c_ctx=7.0))
```

## Disclosure & Licensing
Published anonymously to prioritize open defensive engineering. Conceived and directed by the author, with formal mathematical expressions, LaTeX typesetting, and reference code developed with AI assistance (Google Gemini, December 2026). Released under the **MIT License**.
