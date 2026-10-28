"""Two-part model specifications and estimators shared by notebooks 06 and 07.

Part 1: P(effort tambahan > 0), logit (LPM as comparison). Part 2: OLS on ln(effort tambahan) where > 0.
Standard errors clustered by team. See notebooks/06-two-part-model.ipynb for the rationale.
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

CONTROLS = {
    "S1": "",
    "S2": " + log_est",
    "S3": " + log_est + log_n_assignees",
    "S4": " + log_est + log_n_assignees + C(team_fe) + C(quarter)",
    "S5": " + log_est + log_n_assignees + outside_team + log_n_epics + C(team_fe) + C(quarter)",
}
SPECS = list(CONTROLS)
MEASURES = {"xs": "cross_site", "ent": "site_entropy"}
ASSIGNEE_BINS = ([0, 1, 2, 4, 7, 100], ["1", "2", "3-4", "5-7", "8+"])


def prep(d: pd.DataFrame) -> pd.DataFrame:
    """Model variables on top of analysis_dataset.csv."""
    m = d.copy()
    m["y1"] = m["has_extra"].astype(int)
    m["xs"] = m["cross_site"].astype(int)
    m["ent"] = m["site_entropy"]
    m["log_n_assignees"] = np.log(m["n_assignees"])
    m["log_n_epics"] = np.log(m["n_epics"])
    m["outside_team"] = m["any_outside_team"].astype(int)
    m["assignee_bin"] = pd.cut(m["n_assignees"], ASSIGNEE_BINS[0], labels=ASSIGNEE_BINS[1]).astype(str)
    return m


def clusters(data: pd.DataFrame) -> np.ndarray:
    return data["team"].astype("category").cat.codes.to_numpy()


def fit_logit(formula: str, data: pd.DataFrame):
    return smf.logit(formula, data).fit(disp=0, cov_type="cluster", cov_kwds={"groups": clusters(data)})


def fit_ols(formula: str, data: pd.DataFrame):
    return smf.ols(formula, data).fit(cov_type="cluster", cov_kwds={"groups": clusters(data)}, use_t=True)


def ame(res, term: str) -> pd.Series:
    """Average marginal effect: discrete 0→1 change for a dummy, derivative for a continuous term."""
    sf = res.get_margeff(at="overall", method="dydx", dummy=True).summary_frame()
    r = sf.loc[term]
    return pd.Series({"est": r.iloc[0], "se": r.iloc[1], "p": r.iloc[3], "lo": r.iloc[4], "hi": r.iloc[5]})


def coef(res, term: str) -> pd.Series:
    lo, hi = res.conf_int().loc[term]
    return pd.Series({"est": res.params[term], "se": res.bse[term], "p": res.pvalues[term], "lo": lo, "hi": hi})
