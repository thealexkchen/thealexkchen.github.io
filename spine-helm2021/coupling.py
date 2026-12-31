import json,re,collections,math
from scipy.stats import f
from statistics import median
from pathlib import Path
d=json.loads(Path('spine-data.json').read_text())
norm=lambda n:re.sub(r'[^a-z0-9]','',n.lower())
counts=collections.defaultdict(lambda:collections.defaultdict(list))
for key,value in d['sampleCounts']:
 name,shape=key.rsplit('_',1); counts[norm(name)][shape].append(value)
# The authors' CorrelationHomerSTED.m gets the residual share from sum(residual²)/(n·var(y)), but MATLAB's var already divides by n−1.
# So published R² = 1 − (1 − R²)(n − 1)/n, slightly high. The signature: R²·n is never below 1 in any of the 330 published fits.
def corrected(r,n):return max(0.0,1-(1-r)*n/(n-1))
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
 r2c=[corrected(r2[x],ns[x]) for x in range(2)]
 obs=[pval(r2c[x],ns[x]) for x in range(2)]
 eq=[pval(x,min(ns[:2])) for x in r2c]
 rows.append(dict(id=fit['id'],name=name,n=ns,r2=r2,r2_corrected=r2c,p=obs,p_equal=eq,p_published=[pval(r2[x],ns[x]) for x in range(2)],p_equal_published=[pval(x,min(ns[:2])) for x in r2]))
print('matched',len(rows),'medians',[median(row['n'][j] for row in rows) for j in (0,1)],'obs',[sum(row['p'][j]<.05/110 for row in rows) for j in (0,1)],'equal',[sum(row['p_equal'][j]<.05/110 for row in rows) for j in (0,1)],'r2 higher M',sum(row['r2_corrected'][0]>row['r2_corrected'][1] for row in rows),'min R²·n',min(r*n for fit,row in zip(d['fits'],rows) for r,n in zip(fit['r2'],row['n'])))
assert all(used[k]==len(v['Mushroom']) for k,v in counts.items())
Path('coupling-audit.json').write_text(json.dumps({'test':'F(1,n−2) = (n−2) R²/(1−R²), with R² = 1 − (1 − published R²)·n/(n − 1) because the authors\' script divides by n·variance instead of (n − 1)·variance; p_published and p_equal_published skip that correction; Bonferroni alpha .05/110 independently for each spine class. Equal-count sensitivity fixes the corrected R² while setting both sample sizes to min(nM,nS), not an actual resampling or matched spine analysis. Duplicate abbreviated keys Na/NF identified from target IDs and ordered source groups; see source Table 5 and Table 6.','rows':rows},separators=(',',':')))
