'use strict';
const el=id=>document.getElementById(id);
for(const [id,data] of [['alg',profiles],['sector',sectors]])
  for(const name of Object.keys(data)) el(id).add(new Option(name,name));
let scenario;
function chart(type,title,rows,note,max){
  const card=document.createElement('article');
  function add(parent,tag,text){
    const node=document.createElement(tag);
    node.textContent=text; parent.append(node); return node;
  }
  add(card,'small',type);add(card,'h3',title);
  for(const [label,value,display,style] of rows){
    const row=add(card,'div',''); row.className='row';
    add(row,'span',label);add(row,'b',display);
    if(max){
      const bar=add(card,'div',''); bar.className='bar';
      const fill=add(bar,'div','');fill.className=style||'';
      fill.style.width=(100*value/max)+'%';
    }else row.style.borderLeft='6px solid '+['#098477','#4769ae','#bc512b'][value],row.style.paddingLeft='10px';
  }
  add(card,'p',note);el('cards').append(card);
}
function draw(){
  el('cards').replaceChildren();
  const algorithm=el('alg').value,sector=el('sector').value;
  const [life,migration,year,delay]=['life','duration','year','delay'].map(k=>el(k).valueAsNumber);
  el('life').disabled=/ECDSA|RSA-PSS/.test(algorithm);
  const l=el('life').disabled?0:life;
  if(!el('controls').checkValidity()){
    el('save').disabled=true; el('status').textContent='CHECK INPUTS';
    for(const id of ['value','summary','action','boundary']) el(id).textContent='';
    return;
  }
  el('save').disabled=false;
  const p=plan(algorithm,l,migration,year,delay);
  scenario={base:2026,algorithm,sector,life:l,migration,year,delay,...p,recommendation:profiles[algorithm],sectorCheck:sectors[sector]};
  el('status').textContent=p.status.toUpperCase();
  el('value').textContent=p.review?'Check the key path':Math.abs(p.margin)+' yr '+(p.margin<0?'shortfall':'buffer');
  el('summary').textContent=p.review?'The chosen mechanism alone gives no basis for a break date. Model any vulnerable dependency separately.':
    'Migration finishes in '+p.finish+'. '+(p.signing?'Assume all old verification keys retire then.':'The last exposed data needs secrecy through '+p.horizon+'.')+' Scenario year: '+year+'.';
  el('action').textContent=profiles[algorithm]+' '+sectors[sector];
  el('boundary').textContent='Planning rule: start at zero or negative margin. Reserve the next cycle for one or two years of buffer. Sector changes the checklist only.';
  chart('01 / HISTORICAL','Hardware milestones',[[2021,127,'127 · Eagle'],[2022,433,'433 · Osprey'],[2023,1121,'1,121 · Condor']],'IBM physical qubits. Counts alone cannot predict computing power. No extrapolation to 2040.',1121);
  chart('02 / THEORY','Ideal search effort',[[ '128-bit classical',128,'2¹²⁸'],['128-bit quantum',64,'2⁶⁴','watch'],['256-bit classical',256,'2²⁵⁶'],['256-bit quantum',128,'2¹²⁸','watch']],'Bar length shows the base-2 exponent of query counts. Circuit overhead is excluded.',256);
  chart('03 / MODEL','Physical overhead per logical qubit',[100,500,1000].map(n=>[n+' physical per logical',n,(n*100).toLocaleString('en-US')+' physical']),'Illustrative budget for 100 logical qubits. Hardware assumptions vary. No factoring requirement is implied.',1000);
  chart('04 / CLASSIFICATION','Exposure by cryptographic role',[['RSA, ECDH, ECDSA',2,'Shor exposure'],['AES-256',1,'Search speedup'],['ML-KEM, ML-DSA',0,'PQC candidates']],'Colors group attack models. They do not measure compromise probability.');
  chart('05 / MEASUREMENT','Median paired operation time',[['X25519',105.77,'105.77 µs'],['ML-KEM-768',76.68,'76.68 µs'],['Ed25519',197.11,'197.11 µs','watch'],['ML-DSA-65',1716.39,'1,716.39 µs','watch']],'Green pairs establish a secret. Blue pairs sign and verify. One Linux run, excluding key generation.',1716.39);
  chart('06 / SCENARIO','Security at the assumed threshold',[['RSA transport · '+year,2,'Replace'],['ECC signatures · '+year,2,'Retire old keys'],['AES-256 · '+year,1,'Review wrapping']],'Assumes both public-key problems are tractable that year. Actual thresholds can diverge.');
  chart('07 / CHECKLIST','Sector readiness checkpoints',Object.entries(sectors).map(([k,v])=>[k,k===sector?0:1,v]),'Green marks your selection. These are review prompts. No industry scores were sampled.');
  chart('08 / MODEL','Cost of postponement',[0,1,2,3].map(n=>[n+' yr delay',100*1.1**n,(100*1.1**n).toFixed(1)+' units']),'Illustrative 10% compound annual cost increase, starting at 100 units. Actual costs may fall.',134);
  chart('09 / MILESTONES','Selected adoption timeline',[['2022 · Cloudflare',0,'Edge key exchange'],['2024 · Apple',0,'iMessage PQ3'],['2024 · Chrome 131',0,'ML-KEM rollout']],'Public milestones cover selected product paths. They do not certify a whole provider.');
  const delays=[0,1,2,3].map(n=>[n+' extra years',Math.max(0,p.horizon+n-year)]);
  chart('10 / SCENARIO',p.signing?'Late key retirement':'Recorded-data exposure',delays.map(([k,v])=>[k,v,v+' yr gap','risk']),p.review?'Conditional illustration only, assuming a vulnerable key dependency.':'Gap beyond the scenario year. Delay adds to the selected starting delay. Zero can mean no buffer.',Math.max(1,...delays.map(r=>r[1])));
}
el('controls').oninput=draw;
el('controls').onsubmit=e=>e.preventDefault();
el('controls').onreset=()=>setTimeout(draw,0);
el('save').onclick=()=>{
  const link=document.createElement('a');
  link.href=URL.createObjectURL(new Blob([JSON.stringify(scenario,null,2)],{type:'application/json'}));
  link.download='scenario.json';link.click();setTimeout(()=>URL.revokeObjectURL(link.href),1000);
};
draw();
