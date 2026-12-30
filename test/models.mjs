import assert from 'node:assert/strict';
import { readFileSync, readdirSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { Client } from '@modelcontextprotocol/sdk/client/index.js';
import { StdioClientTransport } from '@modelcontextprotocol/sdk/client/stdio.js';
import { LANGS, getData } from '../dist/data.js';
import { FORMS } from '../dist/catalog.js';
import { photoListing } from '../dist/photoListing.js';
import { exportSchema, prepareRequest, verifyPair } from '../dist/export.js';

// A local package must not offer retired downloads, including via a stale build.
const root = new URL('../', import.meta.url);
const manifest = JSON.parse(readFileSync(new URL('data/manifest.json', root)));
const bundled = ['README.md', 'DATA-LICENSE.md', '3D.md', 'data/manifest.json'];
for (const {file, bytes, sha256} of manifest.files) {
  const contents = readFileSync(new URL('data/'+file, root));
  assert.equal(contents.length, bytes, file);
  assert.equal(createHash('sha256').update(contents).digest('hex'), sha256, file);
}
for (const dir of ['data', 'dist']) {
  for (const file of readdirSync(new URL(dir+'/', root))) bundled.push(dir+'/'+file);
}
for (const file of bundled) {
  assert.doesNotMatch(readFileSync(new URL(file, root), 'utf8'), /\/3d(?:\/|[?#])|ready[-_]3d\b/i, file);
}

const market = JSON.parse(readFileSync(new URL('../data/photo-listings.json',import.meta.url),'utf8'));
assert.equal(getData().openSet.size,400);
assert.equal(Object.keys(market).length,1453);
assert.equal(Object.values(market).filter(x=>x.sky).length,1399);
const hosts = lang => lang==='ru' ? 'https://configurator.vargov.ru' : 'https://vargov.design';
const codes = new Set(Object.keys(market).map(id => id.split('/')[0]));
for (const code of codes) {
  const photoIds = Object.keys(market).filter(key => key.startsWith(code+'/')).map(id => id.split('/')[1]);
  assert.deepEqual(photoListing({code}), {code, lang:'en', status:'photo_ids', photoIds});
}
for(const [id,x] of Object.entries(market)) {
  const [code,photo]=id.split('/');
  assert.deepEqual(Object.keys(x).sort(),['image','sky','slug']);
  assert(x.image.startsWith('/author/'));
  for(const lang of LANGS){
    const r=photoListing({code,photo,lang});
    assert.equal(r.status,'exact_photo');
    assert.equal(r.imageUrl,hosts(lang)+x.image);
    assert.equal(r.threeDdd,'https://3ddd.ru/3dmodels/show/'+x.slug);
    assert.equal(r.threeDsky,x.sky?'https://3dsky.org/3dmodels/show/'+x.slug:undefined);
    assert.equal(r.listing,lang!=='ru'&&x.sky?r.threeDsky:r.threeDdd);
    for (const key of ['examples','catalog','fbx','ifc','preview']) assert(!(key in r), key);
  }
}
assert.equal(photoListing({code:'LC0631',photo:'00010003'}).status,'no_exact_photo');
assert.throws(()=>photoListing({code:'LC0631',photo:'10003',lengthMm:2800}));
assert(photoListing({code:'LC0631-9'}).error);
assert.throws(()=>photoListing({code:'LC0631',fakeKey:1}));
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
    assert(tools.some(t=>t.name==='get_photo_listing'));
    const invoke=(name,args)=>client.callTool({name,arguments:args});
    const hit=await invoke('get_photo_listing',{code:'LC0631',photo:'10003',lang:'en'});
    assert.deepEqual(JSON.parse(hit.content[0].text),photoListing({code:'LC0631',photo:'10003',lang:'en'}));
    assert.deepEqual(Object.keys(tools.find(t=>t.name==='get_photo_listing').inputSchema.properties).sort(), ['code','lang','photo']);
    const ids = await invoke('get_photo_listing',{code:'LC0631'});
    assert(JSON.parse(ids.content[0].text).photoIds.includes('10003'));
    const miss = await invoke('get_photo_listing',{code:'LC0631',photo:'00010003'});
    assert.equal(JSON.parse(miss.content[0].text).status,'no_exact_photo');
    assert((await invoke('get_photo_listing',job)).isError);
    assert((await invoke('get_photo_listing',{code:'LC0631',unknownMeasurement:1})).isError);
    if(enabled){
      const tool=tools.find(x=>x.name==='export_3d');
      assert.deepEqual(tool.inputSchema.properties.form.enum,FORMS);
      assert.equal(tool.annotations.openWorldHint,true);
      assert.equal(tool.annotations.readOnlyHint,false);
      assert((await invoke('export_3d',job)).isError);
    }else assert(!tools.some(x=>x.name==='export_3d'));
  } finally { await client.close(); }
}
console.log('Marketplace: '+Object.keys(market).length+' photos, '+LANGS.length+' languages, '+FORMS.length+' forms, offline and opt-in stdio checks passed.');
