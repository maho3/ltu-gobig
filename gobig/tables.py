"""Emit booktabs LaTeX tables into a paper's tables/ dir."""
from . import paths


def constraint_str(lo, med, hi, fmt='{:.3f}'):
    """median^{+hi-med}_{-med-lo} in LaTeX."""
    return (f'${fmt.format(med)}^{{+{fmt.format(hi - med)}}}'
            f'_{{-{fmt.format(med - lo)}}}$')


def write_table(paper, name, rows, header, caption=None, label=None,
                col_format=None, notes=None):
    """rows: list of lists of strings. Writes a complete table environment body
    (tabular only, so the .tex can be \\input inside a table/deluxetable)."""
    ncol = len(header)
    col_format = col_format or 'l' + 'c' * (ncol - 1)
    lines = [f'\\begin{{tabular}}{{{col_format}}}', '\\toprule',
             ' & '.join(header) + ' \\\\', '\\midrule']
    lines += [' & '.join(r) + ' \\\\' for r in rows]
    lines += ['\\bottomrule', '\\end{tabular}']
    if notes:
        lines.append(f'% {notes}')
    out = paths.assert_writable(paths.table_out(paper, name))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text('\n'.join(lines) + '\n')
    return out
