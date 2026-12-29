"""
Ergaenzung zur Poweranalyse (Design B): H3 mit 8 Vignettenpaaren (4 Lob-Paare, 4 neutrale Paare je Person).
Stand: 2026-12-27 (Fragebogen-Review). Benoetigt: numpy, scipy (getestet mit numpy 2.0.2, scipy 1.13.1).
Aufruf: python3 power_h3_8paare.py
Gleiches Modell wie Abschnitt 5 in power_analyse.py (logistisches Modell, Personen-Zufallsachsenabschnitt SD = 1,
einseitiger Wilcoxon-Vorzeichen-Rang-Test, Nullen verworfen), nur mit 4 statt 2 Paaren je Ton.
Annahmen zu Trefferquoten sind keine Literaturwerte. Unterschiede zwischen den Szenarien (Paaren) sind nicht modelliert.
"""
import warnings
import numpy as np
from scipy import stats

warnings.filterwarnings("ignore", category=RuntimeWarning)
rng = np.random.default_rng(20261227)
ALPHA = 0.05
K = 4  # Paare je Ton


def logit(p):
    return np.log(p / (1 - p))


def sim_h3(p_lob, p_neu, n, k=K, sd_person=1.0, reps=5000):
    hits = 0
    for _ in range(reps):
        u = rng.normal(0, sd_person, n)
        pl = 1 / (1 + np.exp(-(logit(p_lob) + u)))
        pn = 1 / (1 + np.exp(-(logit(p_neu) + u)))
        d = rng.binomial(k, pl) - rng.binomial(k, pn)
        if np.all(d == 0):
            continue
        hits += stats.wilcoxon(d, zero_method="wilcox", alternative="greater").pvalue < ALPHA
    return hits / reps


def dz_h3(p_lob, p_neu, k=K, sd_person=1.0, n=1_000_000):
    u = rng.normal(0, sd_person, n)
    pl = 1 / (1 + np.exp(-(logit(p_lob) + u)))
    pn = 1 / (1 + np.exp(-(logit(p_neu) + u)))
    d = rng.binomial(k, pl) - rng.binomial(k, pn)
    return pl.mean(), pn.mean(), d.mean() / d.std(), np.mean(d == 0)


print("H3: Simulation Wilcoxon (je 4 Paare pro Ton), 5000 Replikationen")
for n in (85, 70):
    for p_lob, p_neu in ((0.85, 0.70), (0.80, 0.60), (0.75, 0.50), (0.90, 0.85)):
        print(f"N = {n}, Trefferquote Lob {p_lob:.2f} vs. neutral {p_neu:.2f}: Power = {sim_h3(p_lob, p_neu, n):.3f}")
for p_lob, p_neu in ((0.85, 0.70), (0.80, 0.60), (0.75, 0.50), (0.90, 0.85)):
    ml, mn, dz, p0 = dz_h3(p_lob, p_neu)
    print(f"Szenario {p_lob:.2f}/{p_neu:.2f}: mittlere Trefferquote {ml:.3f} vs. {mn:.3f}, d_z = {dz:.3f}, Anteil Differenz 0 = {p0:.3f}")
