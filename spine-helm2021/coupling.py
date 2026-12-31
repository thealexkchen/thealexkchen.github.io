import json,re,collections,math
from scipy.stats import f
from statistics import median
from pathlib import Path
d=json.loads(Path('spine-data.json').read_text())
norm=lambda n:re.sub(r'[^a-z0-9]','',n.lower())
counts=collections.defaultdict(lambda:collections.defaultdict(list))
for key,value in d['sampleCounts']:
 name,shape=key.rsplit('_',1); counts[norm(name)][shape].append(value)
alias={'chromogranina':'cga','chromograninb':'cgb','chromograninc':'cgc','parvalbumin':'pva'}
used=collections.Counter(); rows=[]
for fit in d['fits']:
 k=norm(fit['name']); k=alias.get(k,k)
 if 'Atp1a3' in fit['id'] or 'Scn1b' in fit['id']:k='na'
 if 'Nefh' in fit['id'] or 'Nefl' in fit['id']:k='nf'
 m=counts[k]; i=used[k]; used[k]+=1
 name=fit['name']
 if k=='na':name='Na-K-ATPase' if 'Atp1a3' in fit['id'] else 'Na-beta-1'
 if k=='nf':name='Neurofilament H' if 'Nefh' in fit['id'] else 'Neurofilament L'
 assert all(len(m[s])>i for s in ['Mushroom','Stubby','Other']), (fit,k,m)
 ns=[m[s][i] for s in ['Mushroom','Stubby','Other']]
 r2=fit['r2'][:2]
 def pval(r,n):return float(f.sf(r*(n-2)/(1-r),1,n-2)) if 0<=r<1 else 0 if r==1 else None
 obs=[pval(r2[x],ns[x]) for x in range(2)]
 eq=[pval(x,min(ns[:2])) for x in r2]
 rows.append(dict(id=fit['id'],name=name,n=ns,r2=r2,p=obs,p_equal=eq))
print('matched',len(rows),'medians',[median(row['n'][j] for row in rows) for j in (0,1)],'obs',[sum(row['p'][j]<.05/110 for row in rows) for j in (0,1)],'equal',[sum(row['p_equal'][j]<.05/110 for row in rows) for j in (0,1)],'r2 higher M',sum(row['r2'][0]>row['r2'][1] for row in rows))
assert all(used[k]==len(v['Mushroom']) for k,v in counts.items())
Path('coupling-audit.json').write_text(json.dumps({'test':'F(1,n−2) = (n−2) R²/(1−R²); Bonferroni alpha .05/110 independently for each spine class. Equal-count sensitivity fixes R² while setting both sample sizes to min(nM,nS), not an actual resampling or matched spine analysis. Duplicate abbreviated keys Na/NF identified from target IDs and ordered source groups; see source Table 5 and Table 6.','rows':rows},separators=(',',':')))
