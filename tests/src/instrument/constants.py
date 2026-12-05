"""Neutral shared numbers of the suite (TST-001 §3).

Constants only: every value here is stated by the manuscript or by the
round, more than one claim test needs it, and nothing here computes or
asserts — the tests own the assertions.
"""
from __future__ import annotations

# §3.5: "with a 95 % Wilson interval" (Wilson 1927) — the z of every
# Wilson interval the suite recomputes.
Z = 1.96

# The manuscript rounds the estimates it prints («unos 880», «unos 190»):
# reproducir_estimaciones.py compares a recomputed estimate with the
# printed figure at tol=5, the slack that absorbs that rounding.
TOL_ROUND = 5

# reproducir_estimaciones.py's comprobar() passes when
# ``abs(a - b) <= tol + 1e-9`` with its default ``tol = 0``: the round
# declares no slack for a figure it prints exactly. Every exact
# comparison in the suite carries this one epsilon — there is no other
# tolerance beside TOL_ROUND, and no site invents its own.
EQUALITY_EPS = 1e-9

# §4.1 and tab:consultas: the base corpus — "26,546 of the 55,094".
BASE_ALL = 55094
BASE_JOURNAL = 26546

# §4.2: "of the 46 MSC2020 sections searched, 43 have relevant works"
# (tab:territorio carries 46 rows).
N_SECTIONS = 46

# §3.5: "with samples of 20 to 77 per stratum … and 50 from S∧T";
# §4.4: "the estimates rest on samples of 20 to 77 records per stratum".
SAMPLE_MIN = 20   # the blind sample per stratum (r1-n20, pc1_n20, Line 2)
SAMPLE_MID = 50   # the S∧T sample and the n50 stratum samples (r1c-n50)
SAMPLE_MAX = 77   # the largest stratum sample of Line 1

# §3.5: "The samples were drawn with the random sampling function of
# OpenAlex and seed 7" — also the seed of the query grammar of §3.6.
SEED = 7
