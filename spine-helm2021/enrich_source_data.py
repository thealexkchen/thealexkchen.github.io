"""Rebuild audited Helm source metadata and 2D zone masks.
Usage: python enrich_source_data.py /tmp/helm-audit --fetch
Dependencies: numpy scipy openpyxl Pillow.
Fetches only public author sources and pinned pre-audit JSON; no original paper figures or private inputs.
Output: spine-data.corrected.json; spine-zone-masks.json.
"""
from pathlib import Path
import json, hashlib,re, math,sys
import openpyxl, numpy as np
from PIL import Image
from scipy.stats import f as fdist
base=Path(sys.argv[1] if len(sys.argv)>1 and sys.argv[1]!='--fetch' else '.')
if '--fetch' in sys.argv:
 from urllib.request import urlopen, Request
 from urllib.parse import quote
 base.mkdir(parents=True,exist_ok=True);(base/'scripts').mkdir(exist_ok=True)
 upstream='https://raw.githubusercontent.com/MSHelm/Nanomap/028fdcbe22861585d2a8e9f5fe2c390e36d96b5f/'
 supplement='https://static-content.springer.com/esm/art%3A10.1038%2Fs41593-021-00874-w/MediaObjects/41593_2021_874_MOESM'
 items={'spine-data.json':'https://raw.githubusercontent.com/thealexkchen/thealexkchen.github.io/c66b2ebc841ba6bbb993eb4e19049cc3e853b8c6/spine-helm2021/spine-data.json'}
 for i in range(4,10):items[f'source{i}.xlsx']=supplement+str(i)+'_ESM.xlsx'
 for local, remote in {'copy.xlsx':'ProteinDisorderMap/THE COPY NUMBER FILE_SE0.xlsx','allocation.xlsx':'ProteinDisorderMap/protein scores and organelle allocation.xlsx','Mushroom_scores.mat':'ProteinDisorderMap/Mushroom_scores.mat','Flat_scores.mat':'ProteinDisorderMap/Flat_scores.mat','mushroom_zones_plus_background.tif':'ZoneAnalysis/mushroom_zones_plus_background.tif','flat_thin_zones_plus_background.tif':'ZoneAnalysis/flat_thin_zones_plus_background.tif'}.items():items['scripts/'+local]=upstream+quote(remote)
 for name,url in items.items():
  dest=base/name
  if not dest.exists():dest.write_bytes(urlopen(Request(url,headers={'User-Agent':'Helm-reproducibility-audit'}),timeout=120).read())
j=json.load(open(base/'spine-data.json'))
wb=lambda p:openpyxl.load_workbook(base/p,data_only=True)
source4=list(wb('source4.xlsx').active.values)
copy=list(wb('scripts/copy.xlsx')['Tabelle1'].values)
alloc=list(wb('scripts/allocation.xlsx').active.values)
rawnames=[str(r[0]).strip() for r in source4[1:109]]
assert len(rawnames)==108 and len(j['inventory'])==108
names=['active zone','membrane','mitochondria','cytosol','BDNF/Rab3','Chromo/Rab3','Rab11/4 recycling','Rab7 late','Rab5/4 early','ER','Rab9/TGN']
alloc_by_uid={r[2]:(i,r) for i,r in enumerate(alloc,1) if i>1 and isinstance(r[2],str) and r[2]!='#DIV/0!'}
sha=lambda path:hashlib.sha256((base/path).read_bytes()).hexdigest()
key=lambda n:re.sub('[^a-z0-9]','',str(n).lower())
ZONE_PLACED=(0,1,3) # active zone, membrane, cytosol
PLACEMENT_BASIS='The authors set the shares of membrane, cytosol and each organelle by hand, from literature and localization. Membrane and cytosol copies are then spread over the spine by measured STED zone abundance; organelle and vesicle copies go to that compartment. Cytosol here means everything outside membranes and organelles, the PSD included.'
meta=[]
for i,(r,a) in enumerate(zip(j['inventory'],source4[1:109]),2):
 assert r[0].strip()==str(a[0]).strip()
 r[0]=r[0].strip()
 def num(s):return float(str(s).split('±')[0].strip())
 try:
  x=num(r[2]); matches=[(k,c) for k,c in enumerate(copy,1) if isinstance(c[9],(float,int)) and abs(c[9]-x)<.06]
 except ValueError: matches=[(k,c) for k,c in enumerate(copy,1) if key(c[0])==key(r[0])]
 assert len(matches)==1,(r[0],matches)
 k,c=matches[0];uid=c[1];q=c[11]; assert 0<=q<=100
 r[3]=round(q,8)
 ma={'name':r[0],'uid':uid,'geneLabel':c[2], 'supp4Row':i,'copyWorkbookRow':k,'originalSynapticField':a[3], 'colocalizationHomerPercent':q,'spineCopyMethod':'Author workbook biochemical integration (not direct molecular count)','sourceCell':f'Tabelle1!L{k}'}
 if i>=72:ma['originalSynapticIssue']='Repeated block copied from D2:D39 in publisher supplementary table; replaced with pinned copy workbook.'
 elif i<72:ma['originalSynapticIssue']='Publisher supplement stores fraction; source workbook reports percent.'
 if r[0]=='IGF1R':ma['abundanceQuality']='Negative whole-cell copy and SEM and negative related estimates in source; physical abundance invalid. Keep raw for audit only.'
 if uid in alloc_by_uid:
  ai,ar=alloc_by_uid[uid]; raw=[float(x or 0) for x in ar[18:29]];den=sum(raw);ma['allocation']={'sourceRow':ai,'raw':raw,'rawSum':den,'normalizedPercent':[round(x/den*100,8)for x in raw] if den else None,'basis':PLACEMENT_BASIS}
  # Membrane and cytosol copies follow the measured STED zones; every organelle or vesicle share is a literature assignment.
  # The authors' code folds active-zone and PSD proteins into 'cytosol' (for_lego_model_stubby_use_play.m).
  norm=ma['allocation']['normalizedPercent']
  if norm:
   zone=round(sum(norm[z] for z in ZONE_PLACED),6);ma['allocation']['placedBySTEDZonesPercent']=zone;ma['allocation']['placedByLiteraturePercent']=round(100-zone,6)
  if den!=100:ma['allocation']['warning']='Source weights do not sum to 100; normalized for visualization, raw retained.'
 else:ma['allocation']=None
 # Source percentage uncertainty is same as percentage value, not credible. Approximate SEM numerator / fixed total from exact columns, not independent denominator.
 if isinstance(c[52],(int,float)) and isinstance(c[24],(int,float)) and c[24]>0 and isinstance(c[49],(int,float)):
  ma['stubbyPSDPercent']={'sourceMean':c[52],'sourceSEM':c[53],'fixedDenominatorSEM_pp':100*c[49]/c[24],'formula':'100 × exact stubby PSD copy SEM ÷ exact stubby total copies; denominator treated fixed; covariance unavailable; not a validated ratio SEM.'}
 else:ma['stubbyPSDPercent']=None
 # Supplementary Table 2 rounds molarity to 0.1 µM, too coarse for ratios. Keep the workbook's unrounded central values for detected rows.
 exact=[c[22],c[24],c[37],c[39]]
 if all(isinstance(v,(int,float)) and v>0 for v in exact):ma['unrounded']={'copies':exact[:2],'molarityUM':[exact[2]*1e6,exact[3]*1e6],'source':'copy workbook columns W, Y, AL, AN'}
 meta.append(ma)
assert len(meta)==108
# Exact UID-specific fit names, preserve original alias, source name ordering duplicate Na/NF.
counts={}
for i in range(0,len(j['sampleCounts']),3):
 grp=j['sampleCounts'][i:i+3];nm=grp[0][0].rsplit('_',1)[0]; assert all(t[0].rsplit('_',1)[0]==nm for t in grp)
 m={a.rsplit('_',1)[1]:b for a,b in grp};counts.setdefault(key(nm),[]).append([m['Mushroom'],m['Stubby'],m['Other']])
rename={'Atp1a3':'Na-K-ATPase','Scn1b':'Na-beta-1','Nefh':'Neurofilament H','Nefl':'Neurofilament L'}
alias={'ChromograninA':'CgA','ChromograninB':'CgB','ChromograninC':'CgC','Parvalbumin':'PVA'}
used={}
for v in j['fits']:
 uid=v['id'].split('UID-')[1].rsplit('_',1)[0]; n=v['name']; k=key(alias.get(n,n)); assert k in counts,(n,k); idx=used.get(k,0); used[k]=idx+1; v['n']=counts[k][idx];v['uid']=uid;v['sourceCountLabel']=alias.get(n,n);v['originalName']=n;v['name']=rename.get(uid,n)
 assert len(v['n'])==3
assert all(used[k]==len(v) for k,v in counts.items()),(used,counts)
# Summary exponent typography and explicit µM field labels.
j['headers'][3]='Colocalization with Homer1 (%)';j['headers'][10]='Mushroom concentration (µM)';j['headers'][11]='Stubby concentration (µM)'
j['summary'][2]=['number','3.60 ± 0.54 × 10¹⁰','4.27 ± 1.00 × 10⁵','4.62 ± 1.22 × 10⁵','2.90 ± 0.20 × 10⁵']
j['summaryNumeric']={'neuron':[3.60e10,.54e10],'mushroom':[4.27e5,1e5],'stubby':[4.62e5,1.22e5],'presynapse':[2.90e5,.20e5]}
j['inventoryMeta']=meta;j['allocationCompartments']=names
j['subclassKey']={'basis':'ManualSpineClasses.m: geometric mean (10**mean(log10)) of positive measurements separates small vs large; paper Extended Data Fig. 10 describes median borders; actual thresholds not deposited. Occupancies from panel e, rounded, missing/unassigned not forced into classes.','Mushroom':[{'id':i+1,'head':'large' if i&1 else 'small','PSD':'large' if i&2 else 'small','neck':'long' if i&4 else 'short','occupancyPercent':p} for i,p in enumerate([14.12,9.06,8.45,18.53,13.70,8.10,8.41,16.72])],'Stubby':[{'id':i+1,'head':'large' if i&1 else 'small','PSD':'large' if i&2 else 'small','neck':None,'occupancyPercent':p} for i,p in enumerate([34.40,12.19,15.46,35.12])]}
voxelNm=[11*3.067,11*3.067,70];v=np.prod(voxelNm)/1e9
vols={}
for nm,fn,wv,er in [('Mushroom','Mushroom_scores.mat',.13075,.0104),('Stubby','Flat_scores.mat',.1757,.0065)]:
 from scipy.io import loadmat
 z=loadmat(base/'scripts'/fn)['CopyMap']; count=int(np.count_nonzero(z));vols[nm]={'occupiedVoxels':count,'occupiedVolumeUm3':count*v,'referenceVolumeUm3':wv,'candidateERvolumeUm3':None, 'candidateERwarning':'Calreticulin is placed 100% in the ER by the allocation workbook, so its occupied voxels (130 mushroom, 81 stubby; 0.0104/0.0065 µm³) are the ER of the model. They are not a measured ER volume, and the organelle label mask itself is not deposited.'}
j['geometrySource']={'voxelNm':voxelNm,'voxelVolumeUm3':v,'volumes':vols,'paperApproximateVoxelNm':[50,50,50], 'notes':'Author code bins 11×11 EM pixels (3.067 nm) and retains approximately 70-nm serial thickness. Paper Methods gives approximate ~50 nm cubed. Model support is CopyMap>0, not exact EM mask.'}
j['calciumAudit']={'reportedERvolumeUm3':[1.088,1.139],'reportedCalreticulinMolarityUM':[2.26,4.56],'reportedBindingCapacityUM':[56.5,114],'referenceSpineVolumeUm3':[.13075,.1757],'status':'Invalid volume for within-spine ER in both author workbooks; suppress derived conclusion pending clarification. The reported ER volume is larger than entire spine. No verified deposited 3D ER mask; model occupancy is not an independent ER volume measurement.'}
# Provenance for original report inputs, including source raw data hashes.
for k,p in [('copy-workbook','scripts/copy.xlsx'),('allocation-workbook','scripts/allocation.xlsx'),('mushroom-zones-2d','scripts/mushroom_zones_plus_background.tif'),('stubby-zones-2d','scripts/flat_thin_zones_plus_background.tif')]:j['sources'][k]=sha(p)
pin='https://github.com/MSHelm/Nanomap/blob/028fdcbe22861585d2a8e9f5fe2c390e36d96b5f/'
j['provenance']={'copyWorkbook':pin+'ProteinDisorderMap/THE%20COPY%20NUMBER%20FILE_SE0.xlsx','allocationWorkbook':pin+'ProteinDisorderMap/protein%20scores%20and%20organelle%20allocation.xlsx','copyMethod':pin+'CopyNumberAnalysis/compilePostsynapticNumbers.m','subclassMethod':pin+'Clustering/ManualSpineClasses.m','geometryM':pin+'3DModel/for_lego_model_mushroom_organelles.m','geometryS':pin+'3DModel/for_lego_model_stubby_organelles.m','zoneMethod':pin+'3DModel/process_files_for_maps_extract_zone_numbers.m','license':'Publicly deposited author numerical inputs, source repository had no license file; no additional redistribution permission inferred. Derived values with citations and original source links.'}
# Preserve actual source 2D PSD masks as run-length spans, not registered to 3D EM volume.
zones={'description':'Source 151×151 aligned STED zone labels; x=column, y=row, zero based. Not a 3D voxel mask. Only zones 1–3, full source label masks linked. The 3D zone mask input has not been deposited.'}
for n,name in [('Mushroom','mushroom_zones_plus_background.tif'),('Stubby','flat_thin_zones_plus_background.tif')]:
 arr=np.array(Image.open(base/'scripts'/name)); spans=[]
 for y,row in enumerate(arr):
  a=0
  while a<len(row):
   b=a+1
   while b<len(row) and row[b]==row[a]:b+=1
   if row[a] in (1,2,3):spans.append([int(row[a]),int(y),int(a),int(b-1)])
   a=b
 zones[n]={'shape':list(arr.shape),'spans':spans,'source':pin+'ZoneAnalysis/'+name,'counts':{str(k):int(np.sum(arr==k)) for k in range(1,4)}}
(base/'spine-zone-masks.json').write_text(json.dumps(zones,separators=(',',':')))
(base/'spine-data.corrected.json').write_text(json.dumps(j,separators=(',',':')))
print('counts',len(meta),sum(m['allocation']!=None for m in meta),len(j['fits']),vols)
print('fit median',np.median([v['n'] for v in j['fits']],axis=0))
# Published R² divides by n·variance instead of (n−1)·variance; coupling.py explains and applies the same correction.
r2c=lambda r,n:max(0,1-(1-r)*n/(n-1))
for t in (0,1):
 print('fit Bonferroni',t,sum(fdist.sf(r2c(f['r2'][t],f['n'][t])*(f['n'][t]-2)/(1-r2c(f['r2'][t],f['n'][t])),1,f['n'][t]-2)<.05/110 for f in j['fits'] if f['r2'][t]<1))
print('PSD95',next(r for r in meta if r['name']=='PSD95'))
