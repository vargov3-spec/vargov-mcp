import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StdioClientTransport } from '@modelcontextprotocol/sdk/client/stdio.js';
import { LANGS, getData } from '../dist/data.js';
import { FORMS } from '../dist/catalog.js';
import { ready3D } from '../dist/ready.js';
import { exportSchema, prepareRequest, verifyPair } from '../dist/export.js';

const {examples,market} = JSON.parse(readFileSync(new URL('../data/ready-3d.json',import.meta.url),'utf8'));
assert.equal(examples.length,410);
// Each ceiling series in the 24-article release has one verified free-layout example.
const newCodes = JSON.parse(readFileSync(new URL('../integrations/3ds-max/catalog24.json',import.meta.url),'utf8'));
const newInputs = newCodes.filter(row => row.anchor === 'ceiling').map(row => row.code);
assert.equal(newInputs.length,16);
assert.equal(getData().openSet.size,400);
assert.deepEqual(new Set(examples.map(x=>x.sku)),getData().openSet);
for (const code of newInputs) {
  const response=ready3D({code});
  assert.equal(response.status,'examples',code);
  assert.equal(response.examples.length,1,code);
  const [sample]=response.examples;
  assert.equal(sample.mode,undefined,code);
  assert.equal(sample.density,'medium',code);
  const source=examples.find(x=>x.sku===code);
  assert.deepEqual(sample.sizes,source.sizes,code);
  assert.deepEqual(sample.partSizes,source.partSizes,code);
  assert.equal(sample.ifcElementCount,source.ifcElementCount,code);
  const parts=JSON.parse(new URL(sample.parametersUrl).searchParams.get('qr'));
  assert.equal(parts.reduce((sum,x)=>sum+x.qty,0),sample.elements,code);
  if(sample.partSizes) assert.deepEqual(sample.partSizes,Object.fromEntries(parts.map(x=>[x.size,x.qty])),code);
  const orientation=new URL(sample.parametersUrl).searchParams.get('orient')??'vertical';
  assert.equal(ready3D({code,orientation}).examples[0].code,sample.code);
  assert.deepEqual(ready3D({code,orientation:orientation==='horizontal'?'vertical':'horizontal'}).examples,[]);
}
assert.equal(new Set(examples.map(x=>[x.sku,x.mode??x.density].join('-'))).size,examples.length);
assert.equal(Object.keys(market).length,1453);
assert.equal(Object.values(market).filter(x=>x.sky).length,1399);
assert.equal(examples.filter(x=>x.powerPending && x.powerW===null).length,3);
assert.equal(examples.filter(x=>x.additionalG4).length,9);
assert.equal(examples.find(x=>x.sku==='LC0487').mix[1].size,'LC0488 H100');

const hosts = lang => lang==='ru' ? 'https://configurator.vargov.ru' : 'https://vargov.design';
for(const x of examples) {
  const {sku:code,mode,form,density,lengthMm,widthMm,heightMm,topMm,ceilingMm,sizes} = x;
  const query={code,form,density,lengthMm,widthMm,heightMm,topMm,ceilingMm,sizes};
  for(const lang of LANGS) {
    const result=ready3D({code,lang});
    const item=result.examples.find(y=>y.code===x.code);
    assert(item,x.code);
    const prefix=hosts(lang)+'/3d/files/'+code+'-'+(mode??density);
    assert.equal(item.fbx,prefix+'.fbx');
    assert.equal(item.ifc,prefix+'.ifc');
    assert.equal(item.preview,prefix+'.png');
    const u=new URL(item.parametersUrl);
    assert.equal(u.origin,hosts(lang));
    assert.equal(u.searchParams.get('sku'),code);
    assert.equal(u.searchParams.get('lang'),lang);
    assert.equal(u.searchParams.get('step'),'3d');
  }
  if(mode) {
    assert.deepEqual(ready3D({code,heightMm}).examples,[]);
    continue;
  }
  assert.equal(ready3D(query).examples[0].code,x.code);
  for(const k of ['lengthMm','widthMm','heightMm','topMm','ceilingMm']) {
    const miss=ready3D({...query,[k]:query[k]+1});
    assert.equal(miss.status,'no_exact_layout');
    assert(!JSON.stringify(miss).includes('/files/'));
  }
  assert.deepEqual(ready3D({...query,sizes:['no-match']}).examples,[]);
  assert.equal(ready3D({...query,sizes:undefined}).status,'no_exact_layout');
  assert.equal(ready3D({...query,form:form==='cube'?'ring':'cube'}).status,'no_exact_layout');
}
for(const [id,x] of Object.entries(market)) {
  const [code,photo]=id.split('/');
  assert.deepEqual(Object.keys(x).sort(),['image','sky','slug']);
  for(const lang of ['en','ru']){
    const r=ready3D({code,photo,lang});
    assert.equal(r.status,'exact_photo');
    assert.equal(r.imageUrl,hosts(lang)+x.image);
    assert.equal(r.threeDdd,'https://3ddd.ru/3dmodels/show/'+x.slug);
    assert.equal(r.threeDsky,x.sky?'https://3dsky.org/3dmodels/show/'+x.slug:undefined);
    assert.equal(r.listing,lang==='en'&&x.sky?r.threeDsky:r.threeDdd);
    assert(!r.examples);
  }
}
assert.equal(ready3D({code:'LC0631',photo:'00010003'}).status,'no_exact_photo');
assert(ready3D({code:'LC0631',photo:'10003',lengthMm:2800}).error);
assert(ready3D({code:'LC0631-9'}).error);
assert.throws(()=>ready3D({code:'LC0631',fakeKey:1}));
const job={code:'LC0631',lang:'en',lengthMm:2840,widthMm:2840,heightMm:2301,ceilingMm:6200,topMm:621,sizes:['L200','L300'],form:'cascade',density:'airy'};
assert.equal(FORMS.length,21);
for(const form of FORMS) {
  const {url}=prepareRequest(exportSchema.parse({...job,form}));
  assert.equal(url.searchParams.get('form'),form);
  assert.equal(url.searchParams.get('export'),'3d');
}
for(const changes of [{sizes:['L200','L200']},{sizes:['999']},{topMm:4000},{code:'LC0106'},{code:'LC9999'},{sizes:undefined},{path:'/tmp'}]){
  assert.throws(()=>prepareRequest(exportSchema.parse({...job,...changes})));
}
const request=prepareRequest(job);
assert.throws(()=>verifyPair(request,Buffer.from('<html>'),Buffer.from('')),/IFC4/);
for(const enabled of [false,true]){
  const entry=fileURLToPath(new URL('../dist/index.js',import.meta.url));
  const client=new Client({name:'vargov-3d-tests',version:'1.0.0'});
  const env={VARGOV_EXPORT_DIR:enabled?'relative-path':''};
  const transport=new StdioClientTransport({command:process.execPath,args:[entry],env,stderr:'inherit'});
  try {
    await client.connect(transport);
    const {tools}=await client.listTools();
    assert.equal(tools.length,enabled?11:10);
    assert(tools.some(t=>t.name==='get_ready_3d'));
    const invoke=(name,args)=>client.callTool({name,arguments:args});
    const hit=await invoke('get_ready_3d',{code:'LC0631',photo:'10003',lang:'en'});
    assert.deepEqual(JSON.parse(hit.content[0].text),ready3D({code:'LC0631',photo:'10003',lang:'en'}));
    const miss=await invoke('get_ready_3d',job);
    assert.deepEqual(JSON.parse(miss.content[0].text).examples,[]);
    assert((await invoke('get_ready_3d',{code:'LC0631',unknownMeasurement:1})).isError);
    if(enabled){
      const tool=tools.find(x=>x.name==='export_3d');
      assert.deepEqual(tool.inputSchema.properties.form.enum,FORMS);
      assert.equal(tool.annotations.openWorldHint,true);
      assert.equal(tool.annotations.readOnlyHint,false);
      assert((await invoke('export_3d',job)).isError);
    }else assert(!tools.some(x=>x.name==='export_3d'));
  } finally { await client.close(); }
}
console.log('Ready models: '+examples.length+' layouts, '+Object.keys(market).length+' photos, '+FORMS.length+' forms, offline and opt-in stdio checks passed.');
