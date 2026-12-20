#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Independent NumPy cross-check: commutation, rank, dim(S∩wS), exhaustive weight<=3 syndrome-collision test, witness weight.
import json,itertools,numpy as np
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(HERE,'pure_binary_qec_d7_records.json')
if not os.path.exists(P): P=os.path.join(HERE,'..','certificates','pure_binary_qec_d7_records.json')
d=json.load(open(P))
def vec(s):
    n=len(s);x=0;z=0
    for j,c in enumerate(s):
        if c in 'XY': x|=1<<j
        if c in 'ZY': z|=1<<j
    return x,z
for r in d['records']:
    n,m=r['n'],r['m']; S=[vec(s) for s in r['stabilizers']]
    assert len(S)==m
    comm=all(bin(a[0]&b[1]^a[1]&b[0]).count('1')%2==0 for a in S for b in S)
    # rank (canonical descending GF(2) basis)
    rows=[x|(z<<n) for x,z in S];rk=0;basis=[]
    for v in rows:
        for b in basis: v=min(v,v^b)
        if v: basis.append(v);basis.sort(reverse=True);rk+=1
    # F4-linear part: dim(S∩wS) = 2m - dim(S+wS)
    om=[(z)|((x^z)<<n) for x,z in S]
    bs=[]
    for v in rows+om:
        for b in bs: v=min(v,v^b)
        if v: bs.append(v);bs.sort(reverse=True)
    inter=2*m-len(bs)
    # syndromes, 64-bit ints via numpy: syndrome of Pauli (ex,ez) bit i = <row_i,(ex,ez)>
    # single-qubit syndromes
    syn1={}
    for j in range(n):
        for p,(a,b) in {'X':(1,0),'Z':(0,1),'Y':(1,1)}.items():
            s=0
            for i,(x,z) in enumerate(S):
                s|=((((x>>j)&1)&b)^(((z>>j)&1)&a))<<i
            syn1[(j,p)]=s
    ids=[(j,p) for j in range(n) for p in 'XZY']
    arr=np.array([syn1[t] for t in ids],dtype=np.uint64); N=len(ids)
    allsyn=[np.array([0],dtype=np.uint64),arr]
    # weight 2,3 via distinct qubits
    q=np.array([t[0] for t in ids])
    A=arr.reshape(n,3)
    w2=[];
    for i in range(n):
        for j in range(i+1,n):
            w2.append((A[i][:,None]^A[j][None,:]).ravel())
    w2=np.concatenate(w2)
    w3=[]
    for i in range(n):
        for j in range(i+1,n):
            ij=(A[i][:,None]^A[j][None,:]).ravel()
            for k in range(j+1,n):
                w3.append((ij[:,None]^A[k][None,:]).ravel())
    w3=np.concatenate(w3)
    tot=np.concatenate(allsyn+[w2,w3])
    u=np.unique(tot)
    assert comm and rk == m and len(u) == len(tot)
    print(r['record_id'],n,r['k'],'comm',comm,'rank',rk,'dim(S∩wS)',inter,'N',len(tot),'unique',len(u),'collisionfree',len(u)==len(tot))
    w=r['wt7_logical_witness'];wx,wz=vec(w)
    wt_w=sum(c!='I' for c in w)
    comm_w=all(bin(wx&z^wz&x).count('1')%2==0 for x,z in S)
    wrem=wx|(wz<<n)
    for b in basis: wrem=min(wrem,wrem^b)
    not_in_S=(wrem!=0)
    assert wt_w == 7 and comm_w and not_in_S
    print('   witness wt',wt_w,'commutes',comm_w,'not_in_S',not_in_S)
