"""Posterior loading, sampling and calibration helpers."""
import io
import pickle
from pathlib import Path
import numpy as np


# ── pickled ltu-ili / lampe ensembles ─────────────────────────────────────────

class _CPUUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module == 'torch.storage' and name == '_load_from_bytes':
            import torch
            return lambda b: torch.load(io.BytesIO(b), map_location='cpu')
        return super().find_class(module, name)


def load_posterior(model_dir, device='cpu'):
    """Load posterior.pkl from a model dir (GPU-trained pickles load to CPU)."""
    with open(Path(model_dir) / 'posterior.pkl', 'rb') as f:
        ensemble = _CPUUnpickler(f).load()
    ensemble = ensemble.to(device)
    for p in getattr(ensemble, 'posteriors', []):
        p.to(device)
    return ensemble


def sample(posterior, x, n=10000, seed=0):
    import torch
    torch.manual_seed(seed)
    x = torch.as_tensor(np.asarray(x, dtype=np.float32))
    return posterior.sample((n,), x=x, show_progress_bars=False).cpu().numpy()


# ── getdist ───────────────────────────────────────────────────────────────────

def to_getdist(samples, names, labels=None, ranges=None, label=None, weights=None):
    """(n, d) samples -> getdist.MCSamples. labels without $...$."""
    from getdist import MCSamples
    if labels is None:
        labels = names
    return MCSamples(samples=np.asarray(samples), names=names, labels=labels,
                     ranges=ranges, label=label, weights=weights,
                     settings={'mult_bias_correction_order': 0,
                               'smooth_scale_2D': 0.3, 'smooth_scale_1D': 0.3})


# ── calibration ───────────────────────────────────────────────────────────────

def marginal_coverage(samples, trues, nbins=20):
    """Empirical coverage of 1D credible intervals from rank statistics.

    samples: (n_draws, n_test); trues: (n_test,). Returns (centers, coverage, err)."""
    valid = np.isfinite(samples)
    num_samples = valid.sum(axis=0)
    ranks = ((samples < trues[None, :]) & valid).sum(axis=0) / num_samples
    edges = np.linspace(0, 1, nbins + 1)
    centers = 0.5 * (edges[:-1] + edges[1:])
    coverage = (ranks[None, :] <= centers[:, None]).mean(axis=1)
    err = np.sqrt(coverage * (1 - coverage) / trues.shape[0])
    return centers, coverage, err


def median_coverage(samples, trues):
    return (trues < np.median(samples, axis=0)).mean()


def tarp_coverage(samples, trues, references='random', seed=0, **kw):
    """TARP expected vs credibility curves. samples (n_draws, n_test, d), trues (n_test, d)."""
    import tarp
    return tarp.get_tarp_coverage(samples, trues, references=references, seed=seed, **kw)


def joint_z(theta_true, samples, idxs=(0, 4)):
    """Joint Mahalanobis distance of the truth from the posterior median on idxs."""
    idxs = list(idxs)
    s = samples[:, idxs]
    d = theta_true[idxs] - np.median(s, axis=0)
    cov = np.cov(s, rowvar=False)
    return float(np.sqrt(d @ np.linalg.solve(cov, d)))


def summarize(samples, q=(0.16, 0.5, 0.84)):
    """Quantiles along the draw axis."""
    return np.quantile(samples, q, axis=0)
