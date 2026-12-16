const {test}=require('node:test');
const assert=require('node:assert/strict');
const {plan,profiles}=require('../docs/model.js');
const [rsa,dh,sign,pss,aes,hybrid]=Object.keys(profiles);
test('sample windows',()=>{
  assert.deepEqual([2030,2035,2040].map(y=>plan(rsa,10,3,y).margin),[-9,-4,1]);
  assert.deepEqual([2030,2035,2040].map(y=>plan(dh,12,2,y).margin),[-10,-5,0]);
  assert.equal(plan(rsa,10,3,2040,1).status,'Start now');
});
test('role boundaries',()=>{
  for(const k of [sign,pss])assert.equal(plan(k,70,3,2035).horizon,2029);
  for(const k of [aes,hybrid])assert.equal(plan(k,70,3,2035).status,'Review dependencies');
});
test('reject invalid inputs',()=>{
  for(const n of [-1,NaN,3.5,81])assert.throws(()=>plan(rsa,n,2,2035));
  assert.throws(()=>plan('missing',2,2,2035));
});
test('render dashboard with fixture controls',()=>{
  const fs=require('node:fs'),vm=require('node:vm');
  const html=fs.readFileSync('docs/index.html','utf8');
  function element(){return {children:[],style:{},add(o){this.value??=o.value},append(x){this.children.push(x)},replaceChildren(){this.children=[]},checkValidity(){return true}}}
  const nodes=Object.fromEntries([...html.matchAll(/id="([^"]+)"/g)].map(m=>[m[1],element()]));
  [10,3,2035,0].forEach((v,i)=>nodes[['life','duration','year','delay'][i]].valueAsNumber=v);
  const context={Option:class{constructor(v){this.value=v}},document:{getElementById:k=>nodes[k],createElement:element}};
  vm.runInNewContext(['model','view'].map(x=>fs.readFileSync('docs/'+x+'.js','utf8')).join('\n'),context);
  assert.equal(nodes.value.textContent,'4 yr shortfall');
  for(const k of Object.keys(profiles)){
    nodes.alg.value=k; nodes.controls.oninput();
    assert.equal(nodes.cards.children.length,10);
  }
});
