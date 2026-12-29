import {norm,organOf,point,range,filterRows,sphere,thresholdFractions,csvEncode} from './mnp-core.js';
const $=id=>document.getElementById(id),esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const URLS=['mnp-human-data.json','mnp-animal-data.json','mnp-soil-data.json','mnp-method-data.json','mnp-exposure-data.json','mnp-composite-data.json'];
const COLORS={Human:'#90c1f2',Animal:'#e3b579',Soil:'#a5d097',Mulch:'#da9b7c',Method:'#b8a8ee',Food:'#eabc79',Wastewater:'#64d9f1',Marine:'#779fe7'};
const ORG={brain:'Brain and CNS',airway:'Tonsils and upper airway',lung:'Lung and airways',vascular:'Heart, vessels and thrombi',blood:'Blood',liver:'Liver',kidney:'Kidney and urine',gut:'Gut tissues and stool',repro:'Reproductive tissues and fluids',placenta:'Placenta and placental blood',other:'Other tissues / matrices'};
const unique=x=>[...new Set(x)], fmt=n=>new Intl.NumberFormat('en',{maximumSignificantDigits:6}).format(n);
const num=x=>Number.isFinite(x)?fmt(x):'—';
const sf=n=>n===0?'0':Math.abs(n)>=1e6||Math.abs(n)<0.001?n.toExponential(2):fmt(n);
let all=[],filtered=[],category='',organ='brain',page=0,PAGE=24;
function option(el,value,label=value){const o=document.createElement('option');o.value=value;o.textContent=label;el.append(o)}
function sortOptions(id,items){items.filter(Boolean).sort((a,b)=>a.localeCompare(b)).forEach(v=>option($(id),v))}
function setCategory(c){category=c;document.querySelectorAll('[data-cat]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.cat===c)))}
const query=()=>({category,search:$('search').value,polymer:$('polymer').value,method:$('method-filter').value,kind:$('kind').value,unit:$('unit').value,organ:$('organ-select').value,numeric:$('numeric-only').checked});
function resetFilters(){for(const id of ['search','polymer','method-filter','kind','unit','organ-select'])$(id).value='';$('numeric-only').checked=false;setCategory('');page=0}
function jump(c='',search='',p='',o=''){resetFilters();setCategory(c);$('search').value=search;$('polymer').value=p;$('organ-select').value=o;render();$('evidence').querySelector('details[data-atlas-section]')?.setAttribute('open','');$('evidence').scrollIntoView({behavior:'instant',block:'start'})}
const url=r=>/^https:\/\//.test(r.url||'')?esc(r.url):'#limits';
function pyroRisk(r){return /py[-– ]?gc|pyrolysis|ted[-– ]?gc/i.test(r.method||'')&&['Human','Animal','Food'].includes(r.category)}
function lipidBadge(r){return pyroRisk(r)?'<span class="badge lipid-warning" title="Lipid-derived thermal fragments may mimic some polymer markers, particularly polyethylene; requires matrix-matched validation. Not a finding of false positives for every row.">⚠ Lipid interference risk</span>':''}
// Evidence-first alternative: labels describe the measurement family, not a quality score.
function methodFlags(r){
 const m=String(r.method||'');const tags=[];
 if(/py[-–/ ]?gc|pyrolysis|ted[-–/ ]?gc|td[-– ]?ptr|thermal desorption|thermal analysis|thermal.*spectrom/i.test(m))tags.push(['Thermal / bulk signal','Check reporting unit, polymer marker specificity, blanks, matrix-matched recovery and lipid interference. Bulk polymer signal alone does not establish a count or individual particle morphology.']);
 if(/raman|\bsrs\b|\bsers\b|ftir|ldir|o[-– ]?ptir|vibrational|infrared/i.test(m))tags.push(['Chemical spectrum','Inspect actual reference-library match, size window, spectra and fraction of particles confirmed.']);
 if(/sem|\btem\b|\bem\b|microscopy|morpholog|visual|optical|afm/i.test(m))tags.push(['Imaging / morphology','Check whether morphology was independently chemically confirmed; a shape alone does not establish polymer identity.']);
 if(/14c|isotope|label|fluorescen|epifluor|sp[-– ]?icp/i.test(m))tags.push(['Tracer / indirect signal','Check label stability, unbound label controls, reporter specificity and separation from native polymer identification.']);
 if(/subset|selected|subsampl|fraction of|representative|on\s+\d+\s+selected/i.test(m))tags.push(['Subset confirmation','Do not automatically generalize the confirmed fraction to every counted particle or extrapolate a denominator without study-specific assumptions.']);
 if(!tags.length)tags.push(['Method needs source review','No automatic measurement-family assignment. Inspect the paper for method, denominator, controls and detection window.']);
 return '<div class="ef-method-tags" aria-label="Method family, not a quality rating">'+tags.map(([label,tip])=>'<span class="badge ef-method-badge" title="'+esc(tip)+'">'+esc(label)+'</span>').join('')+'</div>';
}
function methodChecks(r){
 const m=String(r.method||'');
 return /py[-–/ ]?gc|pyrolysis|td[-– ]?ptr|thermal/i.test(m)?'Check matrix specificity, blanks, recovery and whether the unit is polymer mass. If the record also includes imaging, assess whether it was performed on the same specimens.':/raman|ftir|ldir|\bsrs\b|\bsers\b|o[-– ]?ptir/i.test(m)?'Check chemical matching criteria, minimum size and whether all or a subset of particles were analyzed.':/microscop|morpholog|visual|optical/i.test(m)?'Check chemical confirmation of the images and avoidance of classification by shape alone.':'Check source for method-specific controls, denominator and reporting basis.';
}
function polymerTags(r){return (r.polymers||[]).map(p=>'<span class="badge">'+esc(p)+'</span>').join('')}
function mini(r){return '<div class="mini-card"><h4><a href="'+url(r)+'">'+esc(r.study)+'</a></h4><p>'+esc(r.matrix)+' · '+esc(r.year)+' · '+esc(r.method)+'</p>'+methodFlags(r)+lipidBadge(r)+(point(r)?'<span class="number">'+fmt(r.value)+' '+esc(r.unit)+'</span>':'')+'<p>'+esc(r.measurement||'Quantitative value not extracted')+'</p></div>'}
function updateBody(){document.querySelectorAll('[data-organ]').forEach(e=>{e.classList.toggle('selected',e.dataset.organ===organ);if(e.tagName.toLowerCase()==='button')e.setAttribute('aria-pressed',String(e.dataset.organ===organ))});
 const rows=all.filter(r=>r.category==='Human'&&(!organ||organOf(r)===organ)).sort((a,b)=>b.year-a.year);
 $('organ-label').textContent=organ?ORG[organ]:'All human matrices';$('organ-count').textContent=rows.length+' source rows · '+rows.filter(point).length+' numerical point estimates';
 $('organ-rows').innerHTML=rows.map(mini).join('')||'<div class="empty">No extracted row for this category yet.</div>';
}
function renderCard(r){
 const quantified=point(r)?'<div class="number">'+fmt(r.value)+'</div><div class="unit">'+esc(r.unit)+'</div>':range(r)?'<div class="number">'+(Number.isFinite(r.low)?fmt(r.low):'—')+' to '+(Number.isFinite(r.high)?fmt(r.high):'—')+'</div><div class="unit">Range/limit as reported · '+esc(r.unit)+'</div>':'<div class="note">No extracted numerical concentration</div>';
 const details=[['Method',r.method],['Evidence-first method check',methodChecks(r)],['Lipid-derived interference',pyroRisk(r)?'Potential confounding: lipids can yield overlapping PE hydrocarbon markers; verify lipid removal, matrix-matched spikes, longer-chain markers, or independently confirmed selectivity. This flag does not establish false positivity.':null],['Sample size',r.n??'Not extracted'],['Size / fraction',r.size],['Reporting basis',r.basis],['Statistic',r.stat],['Interval',r.interval],['Bounds',point(r)&&(Number.isFinite(r.low)||Number.isFinite(r.high))?num(r.low)+' – '+num(r.high):null],['Location',r.geography],['Cohort',r.cohort],['Researcher',r.researcher],['Uncertainty',r.uncertainty],['Debate',r.controversy]].filter(x=>x[1]!=null&&x[1]!=='');
 return '<article class="study-card" style="--lane:'+COLORS[r.category]+'"><div><span class="badge category">'+esc(r.category)+'</span> <span class="badge">'+esc(r.kind)+'</span> <span class="badge">'+esc(r.year)+'</span></div><h3><a href="'+url(r)+'">'+esc(r.study)+' ↗</a></h3><div class="meta">'+esc(r.matrix)+(r.species?' · '+esc(r.species):'')+'</div>'+methodFlags(r)+lipidBadge(r)+quantified+'<p class="measurement">'+esc(r.measurement||'No measurement extracted')+'</p><div class="polymers">'+polymerTags(r)+'</div><details><summary>Measurement, source and limitations</summary><dl>'+details.map(([k,v])=>'<dt>'+esc(k)+'</dt><dd>'+esc(v)+'</dd>').join('')+'</dl><p>'+esc(r.note||'')+'</p><a href="'+url(r)+'">Read source ↗</a></details></article>';
}
function render(){filtered=filterRows(all,query());const sort=$('sort').value;filtered.sort((a,b)=>sort==='study'?a.study.localeCompare(b.study):sort==='matrix'?a.matrix.localeCompare(b.matrix):b.year-a.year||a.study.localeCompare(b.study));const n=filtered.length;page=Math.min(page,Math.max(0,Math.ceil(n/PAGE)-1));$('filter-count').textContent=n+' / '+all.length+' evidence rows · '+filtered.filter(point).length+' numeric points · '+unique(filtered.map(x=>x.url)).length+' distinct source links';let slice=filtered.slice(page*PAGE,(page+1)*PAGE);$('cards').innerHTML=slice.map(renderCard).join('')||'<div class="empty">No matching records. Try another filter or reset.</div>';$('page-info').textContent=(n?page*PAGE+1:0)+' – '+Math.min((page+1)*PAGE,n)+' of '+n;$('prev').disabled=page===0;$('next').disabled=(page+1)*PAGE>=n}
function download(name,text,type){let u=URL.createObjectURL(new Blob([text],{type})),a=document.createElement('a');a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)}
function plotUnits(){let c=$('plot-cat').value,sel=$('plot-unit'),prior=sel.value;$('plot-organ').disabled=c!=='Human';if(c!=='Human')$('plot-organ').value='';sel.innerHTML='';let units=unique(all.filter(r=>r.category===c&&point(r)&&r.unit).map(x=>x.unit)).sort();units.forEach(u=>option(sel,u));if(units.includes(prior))sel.value=prior;else if(c==='Human'&&units.includes('µg/g tissue'))sel.value='µg/g tissue';else if(units.length)sel.value=units[0];renderPlot()}
function renderPlot(){let c=$('plot-cat').value,u=$('plot-unit').value,qs=$('plot-search').value;const points=filterRows(all,{category:c,unit:u,numeric:true,search:qs,organ:c==='Human'?$('plot-organ').value:''}).filter(r=>r.unit===u);const rows=points.filter(r=>r.value>0).sort((a,b)=>b.value-a.value);$('plot-summary').textContent=rows.length+' positive point estimates in '+(u||'selected unit')+(points.length>rows.length?' · '+(points.length-rows.length)+' zero/negative estimates excluded from log scale':'');
 if(!rows.length){$('plot').innerHTML='<div class="empty">No positive numeric estimates in this exact unit and lane.</div>';return}
 const z=rows.map(r=>Math.log10(r.value)),lo=Math.min(...z),hi=Math.max(...z),span=Math.max(.01,hi-lo),left=x=>rows.length===1||hi===lo?50:3+94*(Math.log10(x)-lo)/span;
 $('plot').innerHTML='<div class="plot-axis"><span>Specimen / source</span><div><span>'+fmt(10**lo)+'</span><span>log₁₀ scale</span><span>'+fmt(10**hi)+'</span></div><span>Reported value</span></div>'+rows.map(r=>'<div class="plot-row"><a href="'+url(r)+'" title="'+esc(r.study)+'">'+esc(r.matrix)+' · '+esc(r.year)+(pyroRisk(r)?' ⚠ lipid confounding':'')+'</a><div class="plot-track" title="'+esc(r.measurement||'')+'"><i style="left:'+left(r.value)+'%;background:'+COLORS[r.category]+'"></i></div><div class="value">'+fmt(r.value)+'</div></div>').join('')}
const CHEM=[
 ['PE','Polyethylene','[–CH₂–CH₂–]ₙ','Film, bags, many packaging and mulch materials.'],
 ['PP','Polypropylene','[–CH₂–CH(CH₃)–]ₙ','Packaging, nonwoven materials and fibers.'],
 ['PVC','Polyvinyl chloride','[–CH₂–CHCl–]ₙ','Chlorine-containing vinyl polymer; often contains additives.'],
 ['PS','Polystyrene','[–CH₂–CH(C₆H₅)–]ₙ','Aromatic vinyl polymer, foams and experimental particles.'],
 ['PET','Polyethylene terephthalate','[–O–CH₂CH₂–O–CO–C₆H₄–CO–]ₙ','Aromatic polyester; bottles and textile fibers.'],
 ['PA','Polyamide','–NH–R–CO–','Polyamide is a family; chain length and monomers vary.'],
 ['PA6','Nylon 6','[–NH–(CH₂)₅–CO–]ₙ','Polyamide from a single monomer family.'],
 ['PA66','Nylon 6,6','[–NH–(CH₂)₆–NH–CO–(CH₂)₄–CO–]ₙ','Polyamide from a diamine and dicarboxylic acid.'],
 ['PMMA','Polymethyl methacrylate','[–CH₂–C(CH₃)(COOCH₃)–]ₙ','Acrylic plastic with ester side chains.'],
 ['PC','Polycarbonate','–O–R–O–CO–','Carbonate linkages; polymer family.'],
 ['PU','Polyurethane','–NH–CO–O–R–','Urethane linkage in diverse segmented materials.'],
 ['PTFE','Polytetrafluoroethylene','[–CF₂–CF₂–]ₙ','Fluoropolymer. Distinguish particles from dissolved PFAS.'],
 ['POM','Polyoxymethylene','[–CH₂–O–]ₙ','Acetal polymer.'],
 ['SBR','Styrene–butadiene rubber','Styrene and butadiene copolymer','Elastomer; a constituent of some tire materials.'],
 ['ABS','Acrylonitrile–butadiene–styrene','Three-monomer polymer / blend','Heterogeneous formulation; not a single repeat unit.'],
 ['PLA','Polylactic acid','[–O–CH(CH₃)–CO–]ₙ','Aliphatic polyester used in some biodegradable films.'],
 ['PBAT','Polybutylene adipate terephthalate','Aliphatic + aromatic polyester units','Common component of biodegradable agricultural mulch blends.'],
 ['PBS','Polybutylene succinate','[–O–(CH₂)₄–O–CO–(CH₂)₂–CO–]ₙ','Aliphatic biodegradable polyester under suitable conditions.'],
 ['LDPE','Low-density polyethylene','Branched PE chains','Density/branching grade of polyethylene, common film material.'],
 ['HDPE','High-density polyethylene','Predominantly linear PE chains','Denser grade of polyethylene.'],
 ['Tyre wear','Tire wear particles','Rubber + fillers + other additives','Mixtures, not one polymer; source/material category.']
];
function polymerCards(){let labels=unique(all.flatMap(r=>r.polymers||[])),known=CHEM.map(c=>c[0]);
 const arr=[...CHEM,...labels.filter(x=>!known.includes(x)).map(x=>[x,x,'Source-specific label','Exact label retained; structure or composition is not inferred.'])];
 $('polymer-grid').innerHTML=arr.map(([code,name,formula,desc])=>{let count=all.filter(r=>r.polymers?.includes(code)).length;return '<button class="poly-card" data-poly="'+esc(code)+'"><strong>'+esc(code)+'</strong> · '+esc(name)+'<code>'+esc(formula)+'</code><p>'+esc(desc)+'</p><span class="stat">'+count+' exact-label evidence rows'+(count?' →':' · not in extracted rows')+'</span></button>'}).join('');
 $('polymer-grid').querySelectorAll('button').forEach(b=>b.onclick=()=>{const p=b.dataset.poly;if(labels.includes(p))jump('','',p);else jump('',p)})
}
function renderPhysics(){
 let d=10**+$('diam').value,p=+$('rho').value,m=10**+$('mass').value;const r=sphere(m,d,p);
 $('diam-out').textContent=fmt(d)+' nm';$('rho-out').textContent=p.toFixed(2);$('mass-out').textContent=fmt(m)+' µg/g';$('count-out').textContent=sf(r.count);$('area-out').textContent=sf(r.areaMm2);
 const med=10**+$('med').value,s=+$('spread').value,cut=10**+$('cut').value,fr=thresholdFractions(med,s,cut);
 $('med-out').textContent=fmt(med)+' nm';$('spread-out').textContent=s.toFixed(2);$('cut-out').textContent=fmt(cut)+' nm';$('num-fraction').textContent=(fr.number*100).toFixed(1)+'%';$('mass-fraction').textContent=(fr.mass*100).toFixed(1)+'%';
 const sig=Math.log(s),mu=Math.log(med),X=v=>35+(v-1)/4*450,gs=(l,center)=>Math.exp(-.5*((l-center)/sig)**2),coords=(center)=>Array.from({length:121},(_,i)=>{const e=1+i/120*4;return X(e)+','+(132-100*gs(Math.log(10**e),center))}).join(' ');
 $('size-chart').innerHTML='<path d="M35 14V132H485" fill="none" stroke="#677e83"/><polyline points="'+coords(mu)+'" stroke="#86e3c8" stroke-width="3" fill="none"/><polyline points="'+coords(mu+3*sig*sig)+'" stroke="#ffd191" stroke-width="3" fill="none"/><path d="M'+X(Math.log10(cut))+' 14V132" stroke="#f8f8f0" stroke-dasharray="4 4" stroke-width="2"/><g fill="#b2c6c8" font-size="11"><text x="35" y="149">10 nm</text><text x="445" y="149">100 µm</text><text x="11" y="15">relative</text><text x="100" y="15" fill="#86e3c8">number</text><text x="174" y="15" fill="#ffd191">mass</text></g>';
}
async function init(){
 let pending=await Promise.allSettled(URLS.map(async u=>{let r=await fetch(u);if(!r.ok)throw Error('HTTP '+r.status);let d=await r.json();if(!Array.isArray(d))throw Error('Invalid evidence array');return d}));
 all=pending.flatMap((r,i)=>r.status==='fulfilled'?r.value:[]);
 const failures=pending.flatMap((r,i)=>r.status==='rejected'?[URLS[i]]:[]);
 const ids=new Set;all=all.filter(r=>{if(!r.id||ids.has(r.id))return false;ids.add(r.id);return true});
 $('loading-note').textContent=failures.length?'Incomplete load: '+failures.join(', ')+'. Counts below represent loaded records only.':'Current inventory: all six published evidence files loaded. Multiple rows can come from the same study; no pooled burden or risk ranking.';
 $('n-studies').textContent=unique(all.map(r=>r.url)).length;$('n-records').textContent=all.length;$('n-values').textContent=all.filter(point).length;$('n-polymers').textContent=unique(all.flatMap(r=>r.polymers||[])).length;
 sortOptions('polymer',unique(all.flatMap(r=>r.polymers||[])));sortOptions('method-filter',unique(all.map(r=>r.method)));sortOptions('unit',unique(all.map(r=>r.unit)));
 Object.entries(ORG).forEach(([k,v])=>{option($('organ-select'),k,v);option($('plot-organ'),k,v)});
 $('organ-buttons').innerHTML=Object.entries(ORG).map(([k,v])=>'<button data-organ="'+k+'" aria-pressed="false">'+esc(v)+' ('+all.filter(r=>organOf(r)===k).length+')</button>').join('');
 document.querySelectorAll('[data-organ]').forEach(e=>{e.addEventListener('click',()=>{organ=e.dataset.organ;updateBody()});if(e.tagName.toLowerCase()!=='button'&&e.hasAttribute('tabindex'))e.addEventListener('keydown',evt=>{if(evt.key==='Enter'||evt.key===' '){evt.preventDefault();organ=e.dataset.organ;updateBody()}})});
 $('organ-filter').onclick=()=>jump('Human','','',organ);$('organ-all').onclick=()=>{organ='';updateBody()};
 document.querySelectorAll('[data-cat]').forEach(b=>b.onclick=()=>{setCategory(b.dataset.cat);if(category&&category!=='Human')$('organ-select').value='';page=0;render()});
 document.querySelectorAll('[data-catjump]').forEach(b=>b.onclick=()=>jump(b.dataset.catjump));document.querySelectorAll('[data-find]').forEach(b=>b.onclick=()=>jump('',b.dataset.find));
 for(const id of ['search','polymer','method-filter','kind','unit','organ-select','numeric-only','sort'])$(id).addEventListener(id==='search'?'input':'change',()=>{if(id==='organ-select'&&$('organ-select').value)setCategory('Human');page=0;render()});
 $('clear-filters').onclick=()=>{resetFilters();render()};$('prev').onclick=()=>{page--;render()};$('next').onclick=()=>{page++;render()};
 $('download').onclick=()=>download('mnp-evidence-filtered.json',JSON.stringify(filtered,null,2),'application/json');$('download-csv').onclick=()=>download('mnp-evidence-filtered.csv',csvEncode(filtered),'text/csv;charset=utf-8');
 $('plot-cat').onchange=plotUnits;$('plot-unit').onchange=renderPlot;$('plot-search').oninput=renderPlot;$('plot-organ').onchange=renderPlot;
 for(const id of ['diam','rho','mass','med','spread','cut'])$(id).oninput=renderPhysics;
 const params=new URLSearchParams(location.search);if(params.get('q'))$('search').value=params.get('q');if(Object.keys(COLORS).includes(params.get('category')))setCategory(params.get('category'));
 updateBody();render();plotUnits();polymerCards();renderPhysics();
}
init().catch(e=>{$('loading-note').textContent='Could not initialize the atlas: '+e.message});
