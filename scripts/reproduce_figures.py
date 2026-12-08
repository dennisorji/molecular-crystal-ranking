"""Render six historical figures from saved aggregates; never rerun experiments."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def checked(path, expected):
    require(sha(path) == expected, f'SHA-256 mismatch: {path}')
    return path


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', required=True, type=Path)
    args = parser.parse_args()
    out = args.output_dir.resolve()
    require(not out.exists(), 'Output directory must not already exist.')
    for name in ('figures', 'results', 'notebooks', 'scripts', 'manifests', '.git'):
        require(not out.is_relative_to(ROOT / name), 'Output would touch protected repository files.')
    p2 = read_json(checked(ROOT / 'figures/figure_provenance_v0_2.json', 'e161619d6c135351e25049033c97c75a091ee3d2bef1ea3c65a8fa905234b569'))
    p4 = read_json(checked(ROOT / 'figures/figure_provenance_v0_4.json', 'c508e433ede0c45949de5b9a23f932044099fe2ad4f8f2495a9058773cdd4593'))
    sources = {}
    for entry in p2['sources'].values():
        rel = f"results/notebook_{entry['notebook']}/{entry['file']}"
        sources[rel] = entry['sha256']
        checked(ROOT / rel, entry['sha256'])
    e5 = 'results/notebook_05/figure05_immediate_discovery_extract.json'
    e6 = 'results/notebook_02/figure06_group_size_extract.json'
    sources[e5] = '0208f00ab27fce0fea5545f1defb12f84e3cb4a4c1b3855e7be2d2e18e638a79'
    sources[e6] = 'ba24ac5713a67001f94380eed0ca394202fadcb892e859367aa5d51fe7fcce5a'
    a = read_json(checked(ROOT / e5, sources[e5]))
    b = read_json(checked(ROOT / e6, sources[e6]))
    rows = a['policy_results']
    counts = [r['minima_discovered'] for r in rows]
    regrets = [r['mean_regret_kJ_mol'] for r in rows]
    require([r['policy'] for r in rows] == ['fixed_top_two', 'seed_fisher_information'] and a['development_groups'] == 192 and a['queries_per_policy'] == 384, 'Figure 5 cohort/policy mismatch')
    require(counts == p4['figure_5']['observed_minima'] and regrets == p4['figure_5']['mean_regret_kJ_mol'] and a['CSD_grouped_bootstrap_CI95_kJ_mol'] == p4['figure_5']['paired_interval_kJ_mol'], 'Figure 5 provenance mismatch')
    strata = b['group_size_results']
    groups = [r['groups'] for r in strata]
    baseline = [r['minimum_volume_successes'] for r in strata]
    model = [r['model_successes'] for r in strata]
    require([r['n_candidates'] for r in strata] == [3, 4] and sum(groups) == b['historical_test_groups'] == 49 and b['query_budget'] == 2, 'Figure 6 cohort mismatch')
    require(groups == p4['figure_6']['group_counts'] and baseline == p4['figure_6']['baseline_successes'] and model == p4['figure_6']['model_successes'], 'Figure 6 provenance mismatch')
    frozen = dict(p2['figures'])
    for k in ('figure_5', 'figure_6'):
        frozen[p4[k]['path']] = p4[k]['sha256']
    require(len(frozen) == 6, 'Unexpected figure count')
    for name, digest in frozen.items():
        checked(ROOT / 'figures' / name, digest)
    historical = checked(ROOT / 'scripts/archive/build_preprint_figures_v0_2.py', '50d643c1e91be756bed0a33659a4382ea0b6b3fea71b803319dd859708754b64')
    with tempfile.TemporaryDirectory(prefix='crystal-figures-') as temp:
        stage = Path(temp)
        for rel in sources:
            if rel not in (e5, e6):
                shutil.copyfile(ROOT / rel, stage / Path(rel).name)
        # Change only the historical absolute root in a scratch copy.
        old = "ROOT=Path('/mnt/data')"
        src = historical.read_text(encoding='utf-8')
        require(src.count(old) == 1, 'Unexpected historical script root')
        runner = stage / historical.name
        runner.write_text(src.replace(old, f'ROOT=Path({str(stage)!r})'), encoding='utf-8')
        subprocess.run([sys.executable, str(runner)], check=True, env={**os.environ, 'MPLBACKEND': 'Agg'})
        built = stage / 'Polymorph_Preprint_Figures_v0_2'
        require(sha(built / 'policy_summary_verified_copy.csv') == sources['results/notebook_04/policy_summary_v0_1.csv'], 'Historical embedded policy CSV mismatch')
        # Plotting-only adaptation of the archived v0.4 builder; saved data only.
        fig, ax = plt.subplots(figsize=(7.5, 4.6))
        bars = ax.bar(['Frozen top-two', 'Seed Fisher information'], regrets)
        for bar, num in zip(bars, counts):
            ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+.06, f'{num}/192 minima found', ha='center', fontsize=10)
        ax.set_ylabel('Mean retrospective selection regret (kJ mol$^{-1}$)')
        ax.set_ylim(0, 3.25)
        ax.set_title('Notebook 05: information gain did not improve energy selection')
        fig.text(0.5, 0.015, 'Development-only comparison; 2 queries per group; 192 groups', ha='center', fontsize=9)
        fig.tight_layout(rect=[0, .075, 1, 1])
        fig.savefig(built / p4['figure_5']['path'], dpi=220, bbox_inches='tight')
        plt.close(fig)
        fig, ax = plt.subplots(figsize=(7.5, 4.8))
        x = np.arange(2)
        w = .33
        b1 = ax.bar(x-w/2, [100*(n/g) for n, g in zip(baseline, groups)], width=w, label='Minimum volume')
        b2 = ax.bar(x+w/2, [100*(n/g) for n, g in zip(model, groups)], width=w, label='Frozen geometry ranker')
        for bars, ns in [(b1, baseline), (b2, model)]:
            for bar, k, denom in zip(bars, ns, groups):
                ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+1, f'{k}/{denom}', ha='center', fontsize=9)
        ax.set_xticks(x, ['Three candidates\n(n = 31 groups)', 'Four candidates\n(n = 18 groups)'])
        ax.set_ylim(0, 112)
        ax.set_ylabel('Recorded minimum discovered at 2 queries (%)')
        ax.set_title('Notebook 02: frozen historical test varies by candidate-pool size')
        fig.legend(loc='lower center', bbox_to_anchor=(0.5, 0.01), ncol=2)
        fig.tight_layout(rect=[0, .10, 1, 1])
        fig.savefig(built / p4['figure_6']['path'], dpi=220, bbox_inches='tight')
        plt.close(fig)
        require({p.name for p in built.glob('Fig*.png')} == set(frozen), 'Regenerated figure set mismatch')
        report = {'scope': 'Rendering from verified saved aggregates only; not independent scientific recomputation', 'python': sys.version.split()[0], 'numpy': np.__version__, 'matplotlib': matplotlib.__version__, 'source_sha256': sources, 'figures': {}}
        out.mkdir(parents=True, exist_ok=False)
        for name, digest in sorted(frozen.items()):
            new = sha(built / name)
            shutil.copyfile(built / name, out / name)
            report['figures'][name] = {'archived_sha256': digest, 'regenerated_sha256': new, 'byte_identical': new == digest}
            print(f"{name}: {'byte-identical' if new == digest else 'different bytes; see report'}")
        (out / 'render_report.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    print(f'Saved six regenerated PNGs and render report to {out}')


if __name__ == '__main__':
    main()
