"""Provenance sidecars: record how an intermediate product was made."""
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from . import paths


def git_hash(repo):
    try:
        return subprocess.check_output(
            ['git', '-C', str(repo), 'rev-parse', '--short', 'HEAD'],
            stderr=subprocess.DEVNULL, text=True).strip()
    except Exception:
        return None


def record(product_path, inputs=(), args=None, notes=None):
    """Write <product>.json next to the product."""
    product_path = Path(product_path)
    meta = {
        'product': product_path.name,
        'created': datetime.now().isoformat(timespec='seconds'),
        'host': os.uname().nodename,
        'command': ' '.join(sys.argv),
        'args': vars(args) if hasattr(args, '__dict__') else args,
        'inputs': [str(p) for p in inputs],
        'git': {'ltu-gobig': git_hash(paths.REPO_ROOT),
                'ltu-cmass': git_hash(paths.LTU_CMASS)},
        'notes': notes,
    }
    with open(product_path.with_suffix(product_path.suffix + '.json'), 'w') as f:
        json.dump(meta, f, indent=2)
    return meta
