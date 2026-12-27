# sh_fraction_tools.py — Reference toolkit for the sh-Fraction framework
import math


def sh_fraction(soph_ext: float, soph_recovered: float, eps: float = 1e-6) -> float:
    """Definition 4: Structural Hardness Fraction (sh-Fraction) mu(Pi) in [0, 1)."""
    bounded_rec = min(max(0.0, soph_recovered), max(0.0, soph_ext))
    return (max(0.0, soph_ext) - bounded_rec) / (max(0.0, soph_ext) + eps)


def effective_reach_trajectory(
    gamma: float,
    alpha_max: float = 8.5,
    k: float = 1.1,
    t_c: float = 3.0,
    t_poly: float = 1.0,
    mu_d: float = 0.95,
    sigma_d: float = 0.85,
    cycles: int = 8,
) -> list[tuple[int, float, float]]:
    """Theorem 2: Computes (cycle t, P_eff(t), mu(t)) across Cycles 0..(cycles-1)."""
    results = []
    for t in range(cycles):
        alpha_t = 1.0 + (alpha_max - 1.0) / (1.0 + math.exp(-k * (t - t_c)))
        d_poly = t_poly * (alpha_t ** gamma)
        z = (math.log(d_poly) - mu_d) / (sigma_d * math.sqrt(2.0))
        p_eff = 0.5 * (1.0 + math.erf(z))
        results.append((t, round(p_eff, 4), round(1.0 - p_eff, 4)))
    return results


def extract_tau_skeleton(
    stages: list[str], gradients: list[float], tau: float = 0.45
) -> list[tuple[str, float]]:
    """Corollary 2: Filters a derivation trace to its tau-Skeleton (nabla_V B > tau)."""
    return [(s, g) for s, g in zip(stages, gradients) if g > tau]


def forecast_domain(s_ext: float, gamma_10: float, c_ctx: float) -> dict[str, float]:
    """Section 4.4: Evaluates Tractability Index T(Pi) and sh-Fraction mu(Pi)."""
    if s_ext <= 2.0:
        return {"T_index": 0.0, "sh_fraction": 0.0}
    t_idx = ((s_ext / 10.0) ** 1.0) * ((gamma_10 / 10.0) ** 1.2) * ((c_ctx / 10.0) ** 0.8)
    mu = max(0.0, min(1.0, 1.0 - t_idx))
    return {"T_index": round(t_idx, 3), "sh_fraction": round(mu, 3)}


if __name__ == "__main__":
    print("High-modularity reach (gamma=0.9):", effective_reach_trajectory(0.9))
    print("Frustrated reach (gamma=0.2):", effective_reach_trajectory(0.2))
    print("ML-KEM hard core forecast:", forecast_domain(3.0, 1.0, 7.0))
    print("Side-channel leak forecast:", forecast_domain(7.5, 7.5, 8.0))
