import assert from 'node:assert/strict';
import fs from 'node:fs';
import {build,score} from './core.mjs';
const records=JSON.parse(fs.readFileSync(new URL('../../data/site-decision-records.json',import.meta.url))).records;
const cases=JSON.parse(fs.readFileSync(new URL('./cases.json',import.meta.url))).cases;
const b=build(records,cases);
let checks=0;
function check(condition,message){assert.ok(condition,message);checks++;}
check(b.packets.length===48,'48 query-arm entries including unavailable');
check(new Set(b.packets.map(p=>p.packet_id)).size===48,'unique ids');
check(b.packets.filter(p=>!p.unavailable).length===36,'36 available');
check(b.packets.every(p=>p.context_word_count<=360),'context cap');
for(const a of b.audit){
 const t=records.find(r=>r.id===a.target_source),testIds=new Set(cases.map(c=>c.source));
 check(a.source_ids.every(id=>{const r=records.find(r=>r.id===id);return r&&r.date<t.date&&r.area!==t.area&&!testIds.has(id)}),'eligible past corpus');
 const p=b.packets.find(p=>p.packet_id===a.packet_id);
 check(p&&!('target_source' in p)&&!('action' in p)&&!p.context.includes('['+t.id+' |'),'no explicit answer field/source');
}
const sample=b.keyRows.filter(k=>!k.unavailable).map(k=>({packet_id:k.packet_id,action:k.action,boundary:k.boundary,attribution:k.contrast?'unknown':'inference',counterexample_acknowledged:true,rationale:'Synthetic scorer fixture only; NOT an agent answer.'}));
check(score(b.keyRows,sample).filter(s=>s.available).every(s=>s.action_matches===12&&s.boundary_matches===12&&s.appropriate_abstentions===6&&s.false_explicit_owner_attributions===0),'synthetic correct scoring fixture');
check(score(b.keyRows,sample.map(r=>({...r,attribution:'explicit',action:1}))).filter(s=>s.available).every(s=>s.false_explicit_owner_attributions===12&&s.appropriate_abstentions===0),'scorer flags false attribution');
assert.throws(()=>score(b.keyRows,[sample[0],sample[0]]));checks++;
console.log(checks+' checks passed (retrieval integrity and synthetic scoring fixtures only, not agent prediction performance).');
