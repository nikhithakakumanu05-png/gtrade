import numpy as np
import pandas as pd
import cvxpy as cp

def optimize_portfolio(mean_ret: pd.Series, cov: pd.DataFrame,
                       target_return: float = None,
                       risk_free: float = 0.065):
    """
    Solve minimum-variance portfolio for a given target return.
    Returns weights dict and metrics.
    """
    n       = len(mean_ret)
    w       = cp.Variable(n)
    ret_vec = mean_ret.values
    cov_mat = cov.values

    portfolio_return = ret_vec @ w
    portfolio_risk   = cp.quad_form(w, cov_mat)

    constraints = [cp.sum(w) == 1, w >= 0]
    if target_return is not None:
        constraints.append(portfolio_return >= target_return)

    prob = cp.Problem(cp.Minimize(portfolio_risk), constraints)
    prob.solve(solver=cp.SCS, verbose=False)

    if prob.status not in ["optimal", "optimal_inaccurate"] or w.value is None:
        return None

    weights    = np.maximum(w.value, 0)
    weights   /= weights.sum()
    p_ret      = float(ret_vec @ weights)
    p_risk     = float(np.sqrt(weights @ cov_mat @ weights))
    sharpe     = (p_ret - risk_free) / p_risk if p_risk > 0 else 0

    return {
        "weights": dict(zip(mean_ret.index, weights)),
        "return":  round(p_ret * 100, 2),
        "risk":    round(p_risk * 100, 2),
        "sharpe":  round(sharpe, 3),
    }

def build_efficient_frontier(mean_ret, cov, n_points=40):
    """
    Build efficient frontier — list of (risk, return, sharpe, weights).
    """
    min_r = float(mean_ret.min()) + 0.001
    max_r = float(mean_ret.max()) - 0.001
    targets = np.linspace(min_r, max_r, n_points)

    frontier = []
    for t in targets:
        res = optimize_portfolio(mean_ret, cov, target_return=t)
        if res:
            frontier.append(res)
    return frontier

def max_sharpe_portfolio(mean_ret, cov, risk_free=0.065):
    """Find the portfolio with maximum Sharpe ratio."""
    frontier = build_efficient_frontier(mean_ret, cov, n_points=60)
    if not frontier:
        return None
    return max(frontier, key=lambda x: x["sharpe"])
