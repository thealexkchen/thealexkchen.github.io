#!/usr/bin/env node
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import crypto from 'node:crypto';
import {build,summarize,score} from './core.mjs';
const here=path.dirname(fileURLToPath(import.meta.url));
const fixture=JSON.parse(fs.readFileSync(path.join(here,'cases.json'),'utf8'));
const [cmd,sourceArg,outArg,responseArg]=process.argv.slice(2);
if(!['run','score'].includes(cmd)){
 console.error('Usage: node benchmark.mjs run [public-source.json] [output-dir] | node benchmark.mjs score public-source.json output-dir responses.json');
 process.exit(2);
}
const source=path.resolve(sourceArg||path.join(here,'../../data/site-decision-records.json'));
const out=path.resolve(outArg||'benchmark-output');
const bytes=fs.readFileSync(source);
const sourceSha=crypto.createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
if(sourceSha!==fixture.source_blob_sha)throw Error('Source blob mismatch. Use frozen source at '+fixture.source_commit+'; received '+sourceSha);
const records=JSON.parse(bytes.toString()).records;
const results=build(records,fixture.cases);
const write=(name,data)=>fs.writeFileSync(path.join(out,name),JSON.stringify(data,null,2)+'\n');
fs.mkdirSync(out,{recursive:true});
if(cmd==='run'){
 const blind=path.join(out,'blind'); fs.mkdirSync(blind,{recursive:true});
 for(const p of results.packets.filter(p=>!p.unavailable))fs.writeFileSync(path.join(blind,p.packet_id+'.json'),JSON.stringify(p,null,2)+'\n');
 write('retrieval-audit.json',{source_blob_sha:sourceSha,source_commit:fixture.source_commit,summary:summarize(results.audit),packets:results.audit});
 write('answer-key-reviewer-only.json',results.keyRows);
 console.log(JSON.stringify(summarize(results.audit),null,2));
 console.error('Deliver individual blind packet files only. Never give model the answer key, cases file, audit file or source corpus.');
}else{
 if(!responseArg)throw Error('Responses JSON array required');
 const response=JSON.parse(fs.readFileSync(path.resolve(responseArg),'utf8'));
 if(!Array.isArray(response))throw Error('Responses must be a JSON array');
 const scored=score(results.keyRows,response);
 write('response-score.json',{source_blob_sha:sourceSha,scores:scored,disclaimer:'Automated scoring is limited to structured outputs; reviewers must check rationale and counterexamples.'});
 console.log(JSON.stringify(scored,null,2));
}
