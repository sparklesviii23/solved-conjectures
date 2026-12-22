# (c) 2026 Vlad-Andrei Pomirleanu
"""Preregistered data, numerical paths, measurements and acceptance criteria."""
from seal import ROOT,CREDIT,digest,ensure,read,write
from schur.models import *
from schur.datasets import cases,ORDERS
from schur.observations import TASKS
import fitting

CRITERIA=ROOT/'protocol/criteria.json'
LANGUAGE=ROOT/'protocol/scan.json'
WIDTHS=(64,512,4096)
PARITY_LIMIT=5.
GOAL=2.
IDENTITY=.25
BASELINE=0
DENSE_THRESHOLD=0
LOSSES={'N1':'64-bin cross entropy plus 0.7 weighted contact cross entropy with positive weight 10',
        'N2':'Potential mean square plus 12 times force component mean square',
        'N3a':'Component mean square divided by 0.35 squared',
        'N3b':'64-channel mean square'}
def contract(task,name):
    return dict(author=CREDIT,task=task,model=name,parameters=total(task),controls=0,
                base=BASELINE,dense_threshold=DENSE_THRESHOLD,projection='linear',loss=LOSSES[task],
                precision=precision_for(name),updates=fitting.STEPS[task],batch_size=1,
                query_limit=fitting.QUERIES if pair_task(task) else 0,
                strata=list(fitting.PATTERNS[task]),interval=fitting.INTERVAL,selection='first validation minimum including zero',
                optimizer='AdamW',beta1=.9,beta2=.99,decay=.01,epsilon=1.e-8,gradient_clip=1.,
                warmup=100,peak=.00028,floor=.05,schedule='cosine',seeds=list(fitting.SEEDS),
                slots=list(slots(name)) if name in MODES else [],leaf_size=64 if name in MODES else 0,
                order=MODES[name][1] if name in MODES else 'input')
def validate_contract(info,task,name):
    ensure(name in families(task) and info==contract(task,name),'Contract mismatch')
def controls():
    return dict(author=CREDIT,network_calls=0,cost=0.,maximum_disk=650000000,minimum_free=6979321856,
                memory=9000000000,heap=8000000000,minimum_tests=1200,minimum_corruptions=250,
                tile_bits=0,coordinate_bits=0,widths=list(WIDTHS),parity_ppm=PARITY_LIMIT,systems_target_ppm=GOAL,
                checkpoint_dtype='fp32',observed_sites_minimum=16,base=BASELINE,dense_threshold=DENSE_THRESHOLD,
                parameter_target=750000,tolerance=.005,maximum_identity=IDENTITY)
def registration():
    return dict(author=CREDIT,limits=controls(),
      learning={t:[contract(t,m) for m in families(t)] for t in TASKS},
      cases={t:[list(p) for p in cases(t)] for t in TASKS},
      sources=dict(author=CREDIT,sequence_train=['1AON','1XCK','R1','Scratch'],sequence_validation=['3WU2','R1'],
                   sequence_test=['7K00','4V88'],screened_train=['1AON','1XCK','diamond','silica'],
                   screened_validation=['3WU2','halite'],screened_test=['7K00','4V88','aSi'],
                   displacement=['R2','aSi'],teacher=91027,identity='Global exact matches over longer chain within polymer type',
                   chain_rule='Preserve all test chains, then remove complete validation and training chains on a cross-partition conflict',
                   auxiliary='Retain distinct groups below the threshold across primary and retained partitions'),
      ranking=dict(author=CREDIT,lower=2.,upper=22.,bins=64,cutoff=8.,separation=12,
                   pairs='all unordered',triples='all distinct unordered',primary='tie grouped average precision',
                   secondary='trapezoid',small='128 and 256 for N1, 512 for N2',aggregation='mean seeds per case, then equal cases'),
      systems=dict(author=CREDIT,orders=list(ORDERS),precision=['fp32','fp16','bf16'],
                   modes=[STANDARD,S16,FAST,LOW],shared_state=S16,systems_seed=list(fitting.SEEDS),
                   comparisons='Common selected N2 states, complete AdamW update including gradients, separate setup',
                   reference='same weights in FP32, additional CPU comparisons for deterministic orders through 4096',
                   repeats='three up to 2048 except quadratic above 512, one thereafter, first state warmup',
                   field_seed=fitting.SEEDS[0],source='aSi and scan',clock='synchronized elapsed'),
      rules=dict(author=CREDIT,coordinate_scramble='All N1 common fields, queries, derived representations and outputs',
                 parity='Relative Euclidean norm of outputs and coefficient gradients',
                 audit='Full data paths with input and parameter checks. No target features or external fitted controls.',
                 conservation='Three centered directional differences with step 1/128. Rebuild observation and factors.',
                 postselection='Timing-only updates discarded. No checkpoint writes after selection.',
                 reporting='Figures and prose may follow the lock. No presentation component enters a measured path.'))
def forbidden():
    # A bracketed first letter lets the scan cover its own implementation.
    return (r'(?i)\b(?:[a]i|[l]lms?|[a]gents?|[c]hatgpt|[o]penai|[c]odex|[c]laude|[p]rompts?|[a]ssistants?|'
            r'[n]eurips|[i]clr|[i]cml|[i]jcai|[a]aai|[c]vpr|[e]ccv|[i]ccv|[t]eichm[üu]ller|[f]atgraph|'
            r'[c]ohomolog\w*|[h]olograph\w*|[b]ose[- –]minkowski|[g]alois[- –]feistel|[k]rein[- –]schoenberg|'
            r'[t]eleport\w*|[l]iving\s+virus)\b|/[U]sers/')
def language():return dict(author=CREDIT,pattern=forbidden(),scope='sources, text, archives, figure text and metadata')
def check():
    ensure(read(CRITERIA)==registration() and read(LANGUAGE)==language(),'Protocol mismatch')
if __name__=='__main__':
    write(CRITERIA,registration());write(LANGUAGE,language())
