"""One palette for all three papers. Okabe-Ito colors (colorblind safe).

Use color('quijote') etc. everywhere instead of literal colors so that a
simulation suite looks the same in every figure.
"""
OKABE_ITO = {
    'black': '#000000', 'orange': '#E69F00', 'skyblue': '#56B4E9',
    'green': '#009E73', 'yellow': '#F0E442', 'blue': '#0072B2',
    'vermillion': '#D55E00', 'purple': '#CC79A7', 'grey': '#999999',
}

# Data sources / simulation suites
SUITE = {
    'cmass': OKABE_ITO['black'],          # BOSS CMASS data
    'ltu': OKABE_ITO['vermillion'],       # FastPM + CHARM mocks (ours)
    'quijote': OKABE_ITO['blue'],         # Quijote Rockstar
    'quijote_fof': OKABE_ITO['skyblue'],  # Quijote FoF
    'abacus': OKABE_ITO['orange'],        # AbacusSummit
    'mtng': OKABE_ITO['green'],           # MillenniumTNG
    'pinocchio': OKABE_ITO['grey'],
    'simbig': OKABE_ITO['purple'],
    'planck': OKABE_ITO['yellow'],
    'prior': OKABE_ITO['grey'],
}

# Summary statistics (for lines in P(k)/B(k) panels)
SUMMARY = {
    'P0': OKABE_ITO['blue'], 'P2': OKABE_ITO['vermillion'], 'P4': OKABE_ITO['green'],
    'B0': OKABE_ITO['orange'], 'Q0': OKABE_ITO['purple'], 'nz': OKABE_ITO['black'],
}

LINESTYLE = {'cmass': '-', 'ltu': '-', 'quijote': '--', 'quijote_fof': ':',
             'abacus': '-.', 'mtng': (0, (3, 1, 1, 1))}

# Sequential colormap for cosmology-colored lines (e.g. prior samples by Omega_m)
CMAP_COSMO = 'viridis'


def color(key):
    if key in SUITE:
        return SUITE[key]
    if key in SUMMARY:
        return SUMMARY[key]
    return OKABE_ITO[key]


def linestyle(key):
    return LINESTYLE.get(key, '-')
