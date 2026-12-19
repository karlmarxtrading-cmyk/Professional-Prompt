const assert=require('node:assert/strict');
const sim=require('../src/static/js/lab-core.js');
const tests=[];
function test(name,fn){try{fn();tests.push({name,pass:true});}catch(e){tests.push({name,pass:false,error:e.message});}}
test('Expert inclusive boundary and empty room',()=>{assert.equal(sim.expert(28,true),'R1');assert.equal(sim.expert(27.99,true),'R0');assert.equal(sim.expert(45,false),'R2');});
test('Fuzzy centre, endpoints and overlap',()=>{assert.equal(sim.fuzzy(25).speed,50);assert.equal(sim.fuzzy(10).speed,null);assert.equal(sim.fuzzy(40).speed,null);assert.equal(sim.fuzzy(20).speed,25);assert.equal(sim.fuzzy(30).speed,75);});
test('BFS shortest path, blocked map and no steps',()=>{assert.deepEqual(sim.search('bfs','center').path,[1,2,3,6,9]);assert.deepEqual(sim.search('bfs','blocked').visited,[1]);assert.equal(sim.search('bfs','blocked').done,true);assert.deepEqual(sim.search('bfs','open',0).visited,[]);});
test('DFS order differs, reaches target',()=>{assert.notDeepEqual(sim.search('dfs','open').visited,sim.search('bfs','open').visited);assert.equal(sim.search('dfs','center').path.at(-1),9);});
test('Genetic repeatability, elitism and bounds',()=>{let best=-1;for(let i=0;i<17;i++){let r=sim.genetic(7,12,i);assert.equal(r.pop.length,6);assert.ok(r.best>=best&&r.best<=6);best=r.best;assert.deepEqual(r,sim.genetic(7,12,i));}assert.notDeepEqual(sim.genetic(8,12,0),sim.genetic(7,12,0));});
test('Q update arithmetic and terminal state',()=>{const first=sim.rl(7,0,1);assert.equal(first.last.updated,-.5);let hit=false;for(let i=1;i<60;i++){const r=sim.rl(7,0,i);const x=r.last;assert.equal(x.updated,x.old+.5*(x.reward+.9*x.future-x.old));if(x.to===4){assert.equal(x.future,0);assert.equal(r.state,1);hit=true;}}assert.ok(hit);assert.deepEqual(sim.rl(3,100,50),sim.rl(3,100,50));});
test('Statistics extremes and descriptive variance',()=>{assert.equal(sim.sample(1,7,3).variance,0);assert.equal(sim.sample(0,7,3).mean,0);const r=sim.sample(.5,100,7);assert.equal(r.mean,r.ones/100);assert.equal(r.popVariance,.25);});
test('Held-out confusion matrix and empty precision',()=>{assert.deepEqual(sim.classify(3.5),{tp:1,tn:1,fp:1,fn:1,accuracy:.5,precision:.5,recall:.5});assert.equal(sim.classify(8).precision,null);});
test('Neuron zero and weighted negative sum',()=>{assert.deepEqual(sim.neuron(0,0,0,0,0),{z:0,sigmoid:.5,relu:0});assert.equal(sim.neuron(2,1,-1,1,0).z,-1);});
test('Tokenization punctuation, case, empty input',()=>{assert.deepEqual(sim.tokenize('I do NOT.','words'),['i','do','not','.']);assert.deepEqual(sim.tokenize('A!  B','space'),['A!','B']);assert.deepEqual(sim.tokenize(' ','words'),[]);});
test('Attention weights and probabilities sum to one',()=>{const r=sim.attention(0,0,0);assert.ok(r.w.every(w=>w===1/3));assert.ok(Math.abs(r.p.reduce((a,b)=>a+b)-1)<1e-10);assert.ok(sim.attention(3,0,0).p[0]>.5);});
test('Bilingual retrieval and honest empty result',()=>{assert.equal(sim.rag('keanggotaan fuzzy')[0].row[0],'D1');assert.equal(sim.rag('queue')[0].row[0],'D2');assert.equal(sim.rag('audit evidence')[0].row[0],'D3');assert.deepEqual(sim.rag('pineapple'),[]);});
test('Audit only credits populated explicit labels',()=>{assert.deepEqual(sim.audit('Task: Test\nContext: Class\nOutput: PDF\nEvidence: File'),[true,true,true,true]);assert.deepEqual(sim.audit('Tugas:    \nKonteks: kelas'),[false,true,false,false]);assert.deepEqual(sim.audit('Make it amazing'),[false,false,false,false]);});
console.log(JSON.stringify(tests,null,2));if(tests.some(x=>!x.pass))process.exitCode=1;
