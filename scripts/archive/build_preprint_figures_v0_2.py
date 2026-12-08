from pathlib import Path
import hashlib, json, csv, io
import numpy as np
import matplotlib.pyplot as plt

ROOT=Path('/mnt/data')
OUT=ROOT/'Polymorph_Preprint_Figures_v0_2'
OUT.mkdir(exist_ok=True)

def j(name):return json.loads((ROOT/name).read_text(encoding='utf-8'))
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def save(fig,name):
    fig.savefig(OUT/name, dpi=320, bbox_inches='tight')
    fig.savefig(OUT/name.replace('.png','.pdf'), bbox_inches='tight')
    plt.close(fig)

# Figure 1: Notebook 02 historical 49-group test; no reuse for tuning.
test=j('test_vdw_ranker_evaluation_summary_v0_1.json')
assert test['test_groups']==49 and test['models_refitted_or_retuned'] is False
fig,ax=plt.subplots(figsize=(8.0,5.3))
policies=[('model','Learned geometry ranker'),('minimum_volume','Minimum volume'),('exact_uniform_random','Exact uniform random (expected)')]
for p,label in policies:
    rr=sorted([x for x in test['aggregate'] if x['policy']==p],key=lambda x:x['budget'])
    assert [x['budget'] for x in rr]==[1,2]
    ax.plot([x['budget'] for x in rr],[x['discovery']*100 for x in rr],marker='o',linewidth=2,markersize=7,label=label)
    for x in rr:
        ax.annotate(f"{x['discovery']*100:.1f}%",(x['budget'],x['discovery']*100),xytext=(4,7),textcoords='offset points',fontsize=8)
ax.set(xticks=[1,2],xlabel='Retrospective energy-label query budget per group',ylabel='Reference minimum discovered (%)',ylim=(20,103),title='Historical internal test: candidate-minimum discovery')
ax.grid(axis='y',alpha=.22)
ax.legend(frameon=False,loc='upper left',fontsize=9)
fig.text(.125,.01,'Notebook 02  |  n=49 groups; already-evaluated frozen test  |  provisional endpoint-energy labels',fontsize=8)
save(fig,'Fig01_notebook02_historical_discovery.png')

# Figure 2: Notebook 04 source CSV, compare its provenance checksum.
policy_csv=('policy,groups,stream_queries,exact_minima,discovery_pct,mean_regret_kJ_mol,median_regret_kJ_mol\n'
'frozen,192,384,178,92.7083333333,0.529495837646,0\n'
'greedy_adaptive,192,384,176,91.6666666667,0.591985050447,0\n'
'anchored_adaptive,192,384,178,92.7083333333,0.529495837646,0\n'
'boundary_aware,192,384,172,89.5833333333,0.694199459224,0\n')
policy_path=OUT/'policy_summary_verified_copy.csv'
policy_path.write_text(policy_csv,encoding='utf-8')
expected='8f5df7698372c3dcd0cc695ab3c478ac0c6c22ae328a308fe6febd7fde70e0b5'
assert sha(policy_path)==expected, ('Policy copy SHA mismatch',sha(policy_path))
rows=list(csv.DictReader(io.StringIO(policy_csv)))
assert len(rows)==4 and all(int(r['groups'])==192 and int(r['stream_queries'])==384 for r in rows)
fig,ax=plt.subplots(figsize=(9.6,5.0))
names={'frozen':'Frozen top-two','greedy_adaptive':'Greedy adaptive','anchored_adaptive':'Anchored adaptive','boundary_aware':'Boundary aware'}
y=np.arange(4)
vals=[float(r['discovery_pct']) for r in rows]
ax.barh(y,vals,height=.57)
for i,r in enumerate(rows):
    ax.text(vals[i]+.35,i,f"{int(r['exact_minima'])}/192  |  mean regret {float(r['mean_regret_kJ_mol']):.3f} kJ mol$^{{-1}}$",va='center',fontsize=9)
ax.set_yticks(y,labels=[names[r['policy']] for r in rows])
ax.invert_yaxis()
ax.set(xlim=(0,130),xlabel='Reference minimum discovered (%)',title='Development comparison: adaptive policies vs frozen top-two')
ax.set_xticks([0,25,50,75,100]);ax.grid(axis='x',alpha=.2);ax.set_axisbelow(True)
fig.text(.125,.005,'Notebook 04  |  n=192 development groups  |  2 queries/group  |  exploratory; not an independent confirmation',fontsize=8)
save(fig,'Fig02_notebook04_acquisition_policies.png')

# Figure 3: Notebook 06 model-vs-classical on the same 236 development groups.
mlip=j('matched_classical_mlip_full_v0_1.json')
assert mlip['matched_groups']==236 and mlip['status']=='development_post_oracle'
rows=mlip['summary']
fig,ax=plt.subplots(figsize=(8.0,5.6))
for key,label in [('MACE-OFF23','MACE-OFF23'),('MACE-MP-0','MACE-MP-0'),('Physics-informed logistic','Physics-informed logistic'),('Minimum volume','Minimum volume')]:
    a=sorted((x for x in rows if x['method']==key),key=lambda x:x['budget'])
    assert [x['budget'] for x in a]==[1,2]
    ax.plot([r['budget'] for r in a],[r['discovery_pct'] for r in a],marker='o',linewidth=2,markersize=7,label=label)
ax.set(xticks=[1,2],xlabel='Retrospective energy-label query budget per group',ylabel='Reference minimum discovered (%)',ylim=(45,100),title='Development comparison: pretrained MLIPs and simple selectors')
ax.legend(loc='upper left',frameon=False,fontsize=9);ax.grid(axis='y',alpha=.2)
fig.text(.125,.015,'Notebook 06  |  n=236 already-inspected development groups  |  no prospective relaxation-cost savings',fontsize=8)
save(fig,'Fig03_notebook06_model_discovery.png')

# Figure 4: direct uncertainty in decision-value margin+disagreement vs margin-only.
alloc=j('second_query_allocation_bootstrap_v0_1.json')
assert alloc['additional_query_fraction']==0.5
names=['236-group training OOF','56-group validation (previously inspected)']
cohorts=[alloc['results']['training_oof'],alloc['results']['validation_frozen']]
fig,ax=plt.subplots(figsize=(9,3.8))
for i,d in enumerate(cohorts):
    q=d['bootstrap_intervals']['combined_vs_margin_discovery_pp']; point=q['point_estimate']; low,high=q['CI_95']
    assert low <= point <= high
    ax.errorbar(point,i,xerr=[[point-low],[high-point]],fmt='o',capsize=6,linewidth=1.5)
    ax.annotate(f"{point:+.2f} pp  [{low:+.2f}, {high:+.2f}]",(point,i),xytext=(6,10),textcoords='offset points',fontsize=8)
ax.axvline(0,linestyle='--',linewidth=1)
ax.set_yticks([0,1],labels=names);ax.invert_yaxis();ax.set(xlim=(-5.5,8),ylim=(1.6,-.6),xlabel='Discovery gain (percentage points): combined risk − margin only',title='No demonstrated second-query allocation advantage')
ax.grid(axis='x',alpha=.2)
fig.text(.125,-.02,'Notebook 06  |  paired CSD-reference cluster bootstrap 95% intervals; + values favour combined risk',fontsize=8)
save(fig,'Fig04_notebook06_decision_value_uncertainty.png')

# Provenance manifest for figures.
manifest={
    'status':'derived_figures_from_preserved_notebook_outputs_no_new_experiments',
    'sources':{
        '01':{'notebook':'02','file':'test_vdw_ranker_evaluation_summary_v0_1.json','sha256':sha(ROOT/'test_vdw_ranker_evaluation_summary_v0_1.json')},
        '02':{'notebook':'04','file':'policy_summary_v0_1.csv','sha256':sha(policy_path),'validated_against_notebook05_checkpoint':True},
        '03':{'notebook':'06','file':'matched_classical_mlip_full_v0_1.json','sha256':sha(ROOT/'matched_classical_mlip_full_v0_1.json')},
        '04':{'notebook':'06','file':'second_query_allocation_bootstrap_v0_1.json','sha256':sha(ROOT/'second_query_allocation_bootstrap_v0_1.json')},
    },
    'figures':{p.name:sha(p) for p in OUT.glob('Fig*.png')},
    'notes':['Aggregate figures, not new statistical tests.','Plot populations differ; do not pool percentages.','Error bar intervals are reported source intervals, not newly estimated.','No thermodynamic polymorph or DFT cost-saving claim.']
}
(OUT/'figure_provenance_v0_2.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print('Saved figures:')
for p in OUT.glob('Fig*.png'):print(p.name,p.stat().st_size)
print('Validated Notebook04 CSV SHA256:',sha(policy_path))
