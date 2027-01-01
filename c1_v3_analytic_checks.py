# SPDX-License-Identifier: MIT
# Copyright (c) 2027 Roger Cooperman and A.E. Petrunina V.V.
# GitHub: https://github.com/teknoquants/tier_c1_control_supplement_v3
# DOI: https://doi.org/10.5281/zenodo.25862555
# alphaXiv: https://www.alphaxiv.org/abs/2701.lattice-monte-carlo-validation-controls
# See LICENSE for the full MIT License.
"""Independent, deterministic checks for Supplement S1 v3 (Python 3, stdlib only).

This is not the production sampler, calibration driver or L2 scorer.
It verifies the analytic targets and provides exhaustive reference-geometry tests.
"""
from fractions import Fraction as F
from itertools import product, combinations
import json
import math

P = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
SIGNS = list(product((-1, 1), repeat=len(P)))
q = {p: F(1, p*p) for p in P}
mu = {p: 1 - 2*q[p] for p in P}
counts = {p: (sum(p**m <= 30 for m in range(2, 6, 2)),
              sum(p**m <= 30 for m in range(1, 6, 2))) for p in P}
beta = {p: math.atanh(float(mu[p])**.25) for p in P}
w = {p: counts[p][1]*math.log(p) for p in P}
psi = sum(sum(counts[p])*math.log(p) for p in P)
def mean(m):
    return sum(math.log(p)*(counts[p][0] + float(m[p])*counts[p][1]) for p in P)
def probability(signs):
    return math.prod(q[p] if s == -1 else 1-q[p] for p,s in zip(P, signs))

probs = [probability(s) for s in SIGNS]
assert sum(probs) == 1
G = [psi - 2*sum(w[p] for p,s in zip(P,signs) if s == -1) for signs in SIGNS]
M = mean(mu)
V = sum(float(1-mu[p]**2)*w[p]**2 for p in P)
assert abs(sum(float(a)*b for a,b in zip(probs,G))-M)<1e-12
assert abs(sum(float(a)*(b-M)**2 for a,b in zip(probs,G))-V)<1e-12
targets = {
    "positive": M,
    "N1": mean({p: math.tanh(1.05*beta[p])**4 for p in P}),
    "N2": mean({p: math.tanh(.5*beta[p])**4 for p in P}),
    "N3": psi, "N4": M,
    "N5": sum(math.log(p)*sum(counts[p])*float(mu[p]) for p in P),
    "N6": M, "N7": M, "N8": M,
}
historical = [26.9611283004,27.1682121415,20.2798794582,28.4764985616,
              26.9611283004,25.8950900226,26.9611283004]
for k, exact in zip(("positive","N1","N2","N3","N4","N5","N6"), historical):
    assert abs(targets[k]-exact)<5.1e-11, (k,targets[k],exact)

# N7: triple perturbation; exact marginal and pairwise preservation.
triple = (2,3,5)
cells = list(product((-1,1), repeat=3))
base = {a: math.prod(q[p] if s==-1 else 1-q[p] for p,s in zip(triple,a)) for a in cells}
eps = F(1,1800)
alt = {a: base[a]+eps*math.prod(a) for a in cells}
assert min(alt.values())>0 and sum(alt.values())==1
for k in (1,2):
    for indices in combinations(range(3),k):
        for vals in product((-1,1),repeat=k):
            assert sum(alt[a] for a in cells if tuple(a[i] for i in indices)==vals)==sum(base[a] for a in cells if tuple(a[i] for i in indices)==vals)
assert alt[(-1,-1,-1)]==F(1,1800)
assert sum(abs(alt[a]-base[a]) for a in cells)/2==4*eps

# N8: nested negative events from a common uniform.
pair = {(-1,-1):q[3], (-1,1):q[2]-q[3], (1,-1):F(0), (1,1):1-q[2]}
assert sum(pair.values())==1
assert sum(v for a,v in pair.items() if a[0]==-1)==q[2]
assert sum(v for a,v in pair.items() if a[1]==-1)==q[3]
cov = sum(a[0]*a[1]*v for a,v in pair.items()) - mu[2]*mu[3]
assert cov==F(1,3)
V8=V+2*w[2]*w[3]*float(cov)

# Reference geometry, independently constructed from coordinate endpoints.
vertices=list(product(range(3),repeat=2))
def edge(a,b):
    return tuple(sorted((a,b)))
edges=sorted({edge((i,j),(i+1,j)) for i in range(2) for j in range(3)} |
             {edge((i,j),(i,j+1)) for i in range(3) for j in range(2)})
faces=[]
for i,j in product(range(2),repeat=2):
    v=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
    faces.append(tuple(edges.index(edge(a,b)) for a,b in zip(v,v[1:]+v[:1])))
inc=[tuple(k for k,f in enumerate(faces) if e in f) for e in range(len(edges))]
boundary=[i for i,f in enumerate(inc) if len(f)==1]
assert (len(vertices),len(edges),len(faces),len(boundary))==(9,12,4,8)
assert sum(len(f)==2 for f in inc)==4 and sum(map(len,inc))==16
assert set(boundary)=={i for i in range(12) if sum(i in f for f in faces)%2==1}
def plaquettes(u):
    return tuple(math.prod(u[e] for e in f) for f in faces)
def act(u):
    return -sum(plaquettes(u)) # action with beta=1
def flip(u, e):
    return tuple(-val if i==e else val for i,val in enumerate(u))
def gauge(u,v):
    return tuple(-val if v in edges[i] else val for i,val in enumerate(u))
def wilson(u,ids):
    return math.prod(u[e] for e in ids)
all_states=list(product((-1,1),repeat=12))
for u in all_states:
    ps=plaquettes(u)
    assert wilson(u,boundary)==math.prod(ps)
    for e in range(12):
        assert act(flip(u,e))-act(u)==2*sum(ps[k] for k in inc[e])
    for v in vertices:
        ug=gauge(u,v)
        assert plaquettes(ug)==ps and wilson(ug,boundary)==wilson(u,boundary)
# Mutation witnesses (cold state) for exact structural diagnostics.
cold=(1,)*12
e0=boundary[0]
assert act(flip(cold,e0))-act(cold)==2 # N9 omitted incidence predicts 0
open_path=[e for e in boundary if e!=e0]
endpoint=edges[e0][0]
assert wilson(cold,open_path)==1 and wilson(gauge(cold,endpoint),open_path)==-1

# Numerical propagation of the exact 16-state plaquette kernel in the
# proposed reference sweep order, without drawing random numbers.
# This checks reference warm-up for this schedule only (not another sampler).
def plaquette_warmup(beta_p):
    states = list(product((-1, 1), repeat=4))
    ids = {st: j for j, st in enumerate(states)}
    maps = []
    for adjacent in inc:
        row = []
        for st in states:
            st_new = tuple(-x if k in adjacent else x for k,x in enumerate(st))
            delta = 2*beta_p*sum(st[k] for k in adjacent)
            a = math.exp(-delta) if delta > 0 else 1.0
            row.append((ids[st_new], a))
        maps.append(row)
    mass = [0.0]*16
    mass[ids[(1,)*4]] = 1.0
    for _ in range(1000):
        for row in maps:
            nxt = [0.0]*16
            for j, (k, a) in enumerate(row):
                nxt[k] += mass[j]*a
                nxt[j] += mass[j]*(1-a)
            mass = nxt
    weights = [math.exp(beta_p*sum(st)) for st in states]
    z = sum(weights)
    mass_total = sum(mass)
    return sum(abs(a/mass_total - b/z) for a,b in zip(mass,weights))/2
warmup_tv = {p: plaquette_warmup(beta[p]) for p in P}
assert sum(warmup_tv.values()) < 1e-6, warmup_tv

print(json.dumps({
 "publication": {"github": "https://github.com/teknoquants/tier_c1_control_supplement_v3", "doi": "https://doi.org/10.5281/zenodo.25862555", "alphaxiv": "https://www.alphaxiv.org/abs/2701.lattice-monte-carlo-validation-controls", "license": "MIT", "copyright": "2027 Roger Cooperman and A.E. Petrunina V.V."},
 "scope":"analytic and exhaustive reference-geometry checks only; no sampling",
 "targets":targets, "variance_positive":V, "probability_no_flip":float(probs[-1]),
 "psi":psi, "N7_triple_negative_probability_null":str(base[(-1,-1,-1)]),
 "N7_triple_negative_probability_mutant":str(alt[(-1,-1,-1)]),
 "N7_total_variation_triple":str(4*eps), "N8_covariance_2_3":str(cov),
 "N8_variance":V8, "reference_warmup_sweeps":1000,
 "reference_plaquette_tv_sum":sum(warmup_tv.values()),
 "reference_plaquette_tv_by_prime":warmup_tv,
 "states_checked":len(all_states),
 "local_delta_checks":len(all_states)*len(edges),
 "gauge_checks":len(all_states)*len(vertices),
 "structural_mutation_witnesses":{"N9":"2 vs 0 at beta=1", "N10":"1 to -1"},
 "result":"PASS"
}, indent=2))
