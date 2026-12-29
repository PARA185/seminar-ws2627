"""
Poweranalyse fuer Design B (Online-Befragung Sykophanz-Awareness).
Stand: 2026-12-27. Benoetigt: numpy, scipy (getestet mit numpy 2.0.2, scipy 1.13.1).
Aufruf: python power_analyse.py
Alle Annahmen zu Effektgroessen sind im Auswertungsplan begruendet.
Ergebnisse vor Verwendung in der Arbeit mit G*Power 3.1 gegenpruefen (Faul et al., 2009).
"""
import warnings
import numpy as np
from scipy import stats

# scipy meldet bei sehr grossem Nichtzentralitaetsparameter einen harmlosen Overflow (Power = 1)
warnings.filterwarnings("ignore", category=RuntimeWarning)
rng = np.random.default_rng(20261227)
ALPHA = 0.05
POWER = 0.80
z = stats.norm.ppf


def header(t):
    print("\n" + "=" * 72 + "\n" + t + "\n" + "=" * 72)


# ---------------------------------------------------------------------------
# 1) A-priori: Korrelation r = .30, zweiseitig (Pruefung der Zahl N = 85
#    aus dem Praesentationskonzept), Fisher-z-Naeherung + Monte-Carlo-Kontrolle
# ---------------------------------------------------------------------------
header("1) A-priori-N fuer r = .30 (Fisher-z), alpha = .05, Power = .80")
for tails in (2, 1):
    za = z(1 - ALPHA / tails)
    n = ((za + z(POWER)) / np.arctanh(0.30)) ** 2 + 3
    print(f"{tails}-seitig: N = {n:.2f} -> aufgerundet {int(np.ceil(n))}")


def mc_power_corr(rho, n, tails=2, reps=20000):
    cov = [[1, rho], [rho, 1]]
    hits = 0
    for _ in range(reps):
        x = rng.multivariate_normal([0, 0], cov, size=n)
        r, p = stats.pearsonr(x[:, 0], x[:, 1])
        if tails == 2:
            hits += p < ALPHA
        else:
            hits += (p / 2 < ALPHA) and r > 0
    return hits / reps


print(f"Monte-Carlo-Kontrolle, rho = .30, N = 85, zweiseitig: Power = {mc_power_corr(0.30, 85):.3f}")


# ---------------------------------------------------------------------------
# 2) Sensitivitaet: kleinster nachweisbarer Effekt bei N = 85 bzw. N = 70
# ---------------------------------------------------------------------------
header("2) Sensitivitaet: kleinstes nachweisbares r (Power .80)")
for n in (85, 70):
    for tails in (2, 1):
        r_min = np.tanh((z(1 - ALPHA / tails) + z(POWER)) / np.sqrt(n - 3))
        print(f"N = {n}, {tails}-seitig: r_min = {r_min:.3f}")


def power_f2_increment(f2, n, k_total, q=1, alpha=ALPHA):
    """Power des F-Tests fuer R^2-Zuwachs (q getestete Praediktoren,
    k_total Praediktoren im Gesamtmodell), lambda = f2 * N wie in G*Power."""
    df1, df2 = q, n - k_total - 1
    fcrit = stats.f.ppf(1 - alpha, df1, df2)
    return 1 - stats.ncf.cdf(fcrit, df1, df2, f2 * n)


def power_t_onesided(f2, n, k_total, alpha=ALPHA):
    """Einseitiger t-Test eines einzelnen Regressionskoeffizienten."""
    df = n - k_total - 1
    tcrit = stats.t.ppf(1 - alpha, df)
    return 1 - stats.nct.cdf(tcrit, df, np.sqrt(f2 * n))


def solve(fun, target=POWER, lo=1e-4, hi=1.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if fun(mid) < target:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


header("2b) Sensitivitaet multiple Regression (H4/H5): 1 Praediktor getestet, 7 im Modell")
for n in (85, 70):
    f2_F = solve(lambda f2: power_f2_increment(f2, n, 7))
    f2_t = solve(lambda f2: power_t_onesided(f2, n, 7))
    pr_F = np.sqrt(f2_F / (1 + f2_F))
    pr_t = np.sqrt(f2_t / (1 + f2_t))
    print(f"N = {n}: F-Test (zweiseitig aequivalent) f2_min = {f2_F:.3f} (partielles r = {pr_F:.3f}); "
          f"einseitiger t-Test f2_min = {f2_t:.3f} (partielles r = {pr_t:.3f})")
for f2 in (0.02, 0.15):
    print(f"Power bei N = 85, f2 = {f2}: F-Test = {power_f2_increment(f2, 85, 7):.3f}, "
          f"einseitiger t-Test = {power_t_onesided(f2, 85, 7):.3f}")


# ---------------------------------------------------------------------------
# 3) H1: einseitiger exakter Binomialtest, H0: p <= .50
# ---------------------------------------------------------------------------
header("3) H1: Binomialtest gegen p0 = .50 (einseitig)")
for n in (85, 70):
    k_crit = int(stats.binom.ppf(1 - ALPHA, n, 0.5)) + 1
    alpha_real = stats.binom.sf(k_crit - 1, n, 0.5)
    print(f"N = {n}: kritischer Wert k >= {k_crit} ({k_crit / n:.1%}), tatsaechliches alpha = {alpha_real:.3f}")
    for p1 in (0.60, 0.65, 0.682):
        print(f"   Power bei wahrem Anteil {p1:.3f}: {stats.binom.sf(k_crit - 1, n, p1):.3f}")


# ---------------------------------------------------------------------------
# 4) H2: Test gegen eine Mindestkorrelation, H0: rho >= .30 vs. H1: rho < .30
# ---------------------------------------------------------------------------
header("4) H2: einseitiger Test H0 rho >= .30 (Fisher-z)")
for n in (85, 70):
    se = 1 / np.sqrt(n - 3)
    for rho in (0.0, 0.10, 0.15):
        delta = (np.arctanh(0.30) - np.arctanh(rho)) / se
        print(f"N = {n}, wahres rho = {rho:.2f}: Power = {stats.norm.cdf(delta - z(1 - ALPHA)):.3f}")


# ---------------------------------------------------------------------------
# 5) H3: Typabhaengigkeit der Erkennung (2 Lob-Paare vs. 2 Neutral-Paare je Person)
#    Simulation, einseitiger Wilcoxon-Vorzeichen-Rang-Test auf die Personendifferenz.
#    Annahmen (keine Literaturwerte!): logistisches Modell mit Personen-Zufallsachsenabschnitt SD = 1.
# ---------------------------------------------------------------------------
header("5) H3: Simulation Wilcoxon (je 2 Paare pro Typ), 5000 Replikationen")


def sim_h3(p_lob, p_neu, n, sd_person=1.0, reps=5000):
    logit = lambda p: np.log(p / (1 - p))
    hits = 0
    for _ in range(reps):
        u = rng.normal(0, sd_person, n)
        pl = 1 / (1 + np.exp(-(logit(p_lob) + u)))
        pn = 1 / (1 + np.exp(-(logit(p_neu) + u)))
        d = rng.binomial(2, pl) - rng.binomial(2, pn)
        if np.all(d == 0):
            continue
        p = stats.wilcoxon(d, zero_method="wilcox", alternative="greater").pvalue
        hits += p < ALPHA
    return hits / reps


for n in (85, 70):
    for p_lob, p_neu in ((0.85, 0.70), (0.80, 0.60), (0.75, 0.50)):
        print(f"N = {n}, Trefferquote Lob {p_lob:.2f} vs. neutral {p_neu:.2f}: Power = {sim_h3(p_lob, p_neu, n):.3f}")


def dz_h3(p_lob, p_neu, sd_person=1.0, n=1_000_000):
    """Mittlere Trefferquoten ueber alle Personen und Effektgroesse d_z der Szenarien
    (fuer die Gegenpruefung in G*Power, Wilcoxon matched pairs)."""
    logit = lambda p: np.log(p / (1 - p))
    u = rng.normal(0, sd_person, n)
    pl = 1 / (1 + np.exp(-(logit(p_lob) + u)))
    pn = 1 / (1 + np.exp(-(logit(p_neu) + u)))
    d = rng.binomial(2, pl) - rng.binomial(2, pn)
    return pl.mean(), pn.mean(), d.mean() / d.std()


for p_lob, p_neu in ((0.85, 0.70), (0.80, 0.60), (0.75, 0.50)):
    ml, mn, dz = dz_h3(p_lob, p_neu)
    print(f"Szenario {p_lob:.2f}/{p_neu:.2f}: mittlere Trefferquote {ml:.3f} vs. {mn:.3f}, d_z = {dz:.3f}")


# ---------------------------------------------------------------------------
# 6) Explorativ E1: Vergleich abhaengiger Korrelationen (Steiger, 1980, Z*)
#    r_jk = Selbsteinschaetzung-Pruefverhalten, r_jh = Erkennung-Pruefverhalten,
#    r_kh = Selbsteinschaetzung-Erkennung. Annahmen illustrativ.
# ---------------------------------------------------------------------------
header("6) E1: Steiger-Test, Monte-Carlo (zweiseitig), 5000 Replikationen")


def steiger_z(rjk, rjh, rkh, n):
    rbar = (rjk + rjh) / 2
    s = (rkh * (1 - 2 * rbar ** 2) - 0.5 * rbar ** 2 * (1 - 2 * rbar ** 2 - rkh ** 2)) / (1 - rbar ** 2) ** 2
    return (np.arctanh(rjk) - np.arctanh(rjh)) * np.sqrt(n - 3) / np.sqrt(2 - 2 * s)


def sim_steiger(rjk, rjh, rkh, n, reps=5000):
    cov = np.array([[1, rjk, rjh], [rjk, 1, rkh], [rjh, rkh, 1]])
    hits = 0
    for _ in range(reps):
        x = rng.multivariate_normal([0, 0, 0], cov, size=n)
        c = np.corrcoef(x, rowvar=False)
        zs = steiger_z(c[0, 1], c[0, 2], c[1, 2], n)
        hits += 2 * stats.norm.sf(abs(zs)) < ALPHA
    return hits / reps


print(f"Typ-I-Fehler-Kontrolle (r_jk = r_jh = .25, r_kh = .15, N = 85): {sim_steiger(0.25, 0.25, 0.15, 85):.3f}")
for rjk, rjh in ((0.40, 0.15), (0.45, 0.10)):
    print(f"r_jk = {rjk}, r_jh = {rjh}, r_kh = .15, N = 85: Power = {sim_steiger(rjk, rjh, 0.15, 85):.3f}")
