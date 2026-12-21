"""Parameter names, LaTeX labels, prior ranges and fiducial values."""
import csv
from pathlib import Path

COSMO = ['Omega_m', 'Omega_b', 'h', 'n_s', 'sigma_8']
COSMO_TEX = {
    'Omega_m': r'$\Omega_{\rm m}$', 'Omega_b': r'$\Omega_{\rm b}$', 'h': r'$h$',
    'n_s': r'$n_{\rm s}$', 'sigma_8': r'$\sigma_8$',
}
# getdist wants labels without $...$
COSMO_GETDIST = {k: v.strip('$') for k, v in COSMO_TEX.items()}

# Quijote latin hypercube prior (params/latin_hypercube_params.txt)
PRIOR = {
    'Omega_m': (0.1, 0.5), 'Omega_b': (0.03, 0.07), 'h': (0.5, 0.9),
    'n_s': (0.8, 1.2), 'sigma_8': (0.6, 1.0),
}
# Quijote fiducial cosmology
FIDUCIAL = {'Omega_m': 0.3175, 'Omega_b': 0.049, 'h': 0.6711,
            'n_s': 0.9624, 'sigma_8': 0.834}

NOISE = ['sigma_rad', 'sigma_tran']
NOISE_TEX = {'sigma_rad': r'$\sigma_{\rm rad}$', 'sigma_tran': r'$\sigma_{\rm tran}$'}

# Summary statistic names as they appear in model-tree directory names
SUMMARY_TEX = {
    'nbar': r'$\bar{n}$', 'nz': r'$n(z)$',
    'Pk0': r'$P_0$', 'Pk2': r'$P_2$', 'Pk4': r'$P_4$',
    'Bk0': r'$B_0$', 'EqBk0': r'$B_0^{\rm eq}$', 'SqBk0': r'$B_0^{\rm sq}$', 'Qk0': r'$Q_0$',
}
UNITS = {
    'k': r'$k\ [h\,{\rm Mpc}^{-1}]$',
    'Pk': r'$P(k)\ [h^{-3}\,{\rm Mpc}^{3}]$',
    'Mpch': r'$[h^{-1}\,{\rm Mpc}]$',
}


def summary_tex(summary):
    """'zPk0+zPk2+zPk4+zBk0' -> '$P_0$, $P_2$, $P_4$, $B_0$'"""
    parts = []
    for p in summary.split('+'):
        p = p[1:] if p.startswith('z') and p[1:] in SUMMARY_TEX else p
        parts.append(SUMMARY_TEX.get(p, p))
    return ', '.join(parts)


def shorten_hod(name):
    """Compact an hodprior.csv parameter name for an axis label."""
    name = name.replace('mean_occupation_', '')
    name = name.replace('_assembias_param1', '_ab')
    name = name.replace('conc_gal_bias_satellites', 'c_sat')
    name = name.replace('centrals', 'cen').replace('satellites', 'sat')
    name = name.replace('sigma_logM', r'$\sigma_{\log M}$')
    name = name.replace('alpha', r'$\alpha$')
    return name


def hod_names(model_dir):
    """HOD parameter names in theta order from a model dir's hodprior.csv."""
    hp = Path(model_dir) / 'hodprior.csv'
    if not hp.exists():
        return []
    with open(hp) as fh:
        return [row[0] for row in csv.reader(fh) if row]


def theta_labels(model_dir, n_params, tex=True):
    """Labels for a full theta vector: cosmology, HOD (from hodprior.csv), noise."""
    cosmo = [COSMO_TEX[c] if tex else c for c in COSMO]
    hod = [shorten_hod(h) for h in hod_names(model_dir)]
    noise = [NOISE_TEX[n] if tex else n for n in NOISE]
    labels = cosmo + hod + noise
    if len(labels) != n_params:
        n_hod = max(0, n_params - len(cosmo) - len(noise))
        labels = (cosmo + [f'hod{i}' for i in range(n_hod)] + noise)[:n_params]
    return labels
