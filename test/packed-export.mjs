// Regression fixtures from the standard FBX groups. Repeated roles denote
// separate finishes. Sizes, zone dimensions and IFC totals come from the library.
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { exportSchema, prepareRequest, verifyPair } from '../dist/export.js';

const {examples} = JSON.parse(readFileSync(new URL('../data/ready-3d.json', import.meta.url)));
const kits = {
  LC0557: [['p234',14], ['p1410',75], ['p1410',36]],
  LC0632: [['p3148',18], ['p48',18]],
  LC0633: [['p1582',28]],
  LC0634: [['p2350',50], ['p2350',3]],
  LC0635: [['p1402',19], ['p1402',19], ['p1402',24], ['p48',29]],
  LC0636: [['p4616',15], ['p4616',13], ['p4616',14]],
  LC0637: [['p1191',82]],
  LC0638: [['p3239',38]],
  LC0639: [['p3239',49], ['p10846',48]],
  LC0640: [['p2548',58], ['p2548',58], ['p48',58]],
  LC0641: [['p3000',35], ['p3000',35]],
  LC0642: [['p1622',54], ['p1410',33]],
  LC0643: [['p1570',27], ['p1570',27], ['p3288',51], ['p3122',126]],
  LC0644: [['p4954',26], ['supply-cable',26]],
  LC0645: [['p2376',168], ['p2376',54], ['p72',74], ['p72',74]],
  LC0646: [['p1203',99], ['p1203',116]],
};
function step(properties) {
  const body = Object.entries(properties).map(([key,value]) =>
    "#1=IFCPROPERTYSINGLEVALUE('" + key + "',$,IFCLABEL('" + value + "'),$);").join('\n');
  return Buffer.from("ISO-10303-21;\nFILE_SCHEMA(('IFC4'));\nIFCCARTESIANPOINTLIST3D(...);\n" + body + '\nEND-ISO-10303-21;');
}
function header(job) {
  return '; FBX 7.4.0 project file\n; Vargov Design configurator — ' + job.code + '-' +
    [job.lengthMm,job.widthMm,job.heightMm].join('x') + '\nVertices: *9\nPolygonVertexIndex: *3\nConnections:\n';
}
function requestFor(row) {
  const {sku:code, lengthMm,widthMm,heightMm,ceilingMm,topMm,form,density,sizes} = row;
  return prepareRequest(exportSchema.parse({code,lengthMm,widthMm,heightMm,ceilingMm,topMm,form,density,sizes,lang:'ru'}));
}
for (const [code,groups] of Object.entries(kits)) {
  const row = examples.find(x => x.sku === code);
  const request = requestFor(row);
  assert.equal(request.url.searchParams.get('step'),'3d');
  assert.equal(request.url.searchParams.has('export'),false);
  const properties = {
    ArticleCode:code, ConfigurationCode:row.code, ConfigurationUrl:row.url,
    CeilingHeight:row.ceilingMm, ClearanceToCeiling:row.topMm, ElementCount:row.ifcElementCount ?? row.elements,
    ...(code==='LC0645' ? {SuspensionCount:74, PiecesPerPendant:3} : {}),
  };
  const mesh = header(request.job) + [...groups, ['ceiling',row.mounts]].flatMap(([role,n],group) =>
    Array.from({length:n},(_,i)=>'"Model::'+role+'_'+group+'_'+(i+1)+'", "Mesh"')).join('\n');
  const check = (changes={}, text=mesh) => verifyPair(request,step({...properties,...changes}),Buffer.from(text));
  const verified = check();
  assert.equal(verified.elementCount,row.elements,code);
  assert.equal(verified.ifcElementCount,properties.ElementCount,code);
  const dimensions = [row.lengthMm,row.widthMm,row.heightMm].join(' × ')+' mm';
  assert.deepEqual(check({CompositionSize:dimensions}),verified);
  assert.throws(()=>check({CompositionSize:'1 × 2 × 3 mm'}),/dimensions/);
  assert.throws(()=>check({CeilingHeight:row.ceilingMm+1}),/dimensions/);
  assert.throws(()=>check({ElementCount:properties.ElementCount+1}),/counts/);
  const changed = new URL(row.url);
  changed.searchParams.set('w',String(row.lengthMm+1));
  assert.throws(()=>check({ConfigurationUrl:changed.href}),/changed w/);
  assert.throws(()=>check({},mesh.replace(code+'-',code+'-1-')),/FBX/);
  assert.throws(()=>check({},mesh.replace('_0_1"', '_0_2"')),/duplicate/);
  assert.throws(()=>check({},mesh.replace('_0_1"', '_0_9999"')),/Missing FBX/);
  assert.throws(()=>check({},mesh.replaceAll('Model::'+groups[0][0]+'_','Model::unknown_')),/counts/);
  if (code==='LC0645') {
    assert.equal(verified.pendants,74);
    assert.equal(verified.piecesPerPendant,3);
    assert.throws(()=>check({SuspensionCount:73}),/counts/);
    assert.throws(()=>check({PiecesPerPendant:2}),/counts/);
  }
  if (code==='LC0643') assert.throws(()=>requestFor({...row,sizes:['L50']}),/requires L150/);
}

// The original path still needs an explicit IFC size and a continuous index.
const old = requestFor(examples.find(x=>x.sku==='LC0631' && !x.mode));
const {code,job,url} = old;
assert.equal(url.searchParams.get('export'),'3d');
const props = {ArticleCode:code, ConfigurationCode:code+'-ABC', ConfigurationUrl:url.href,
  ClearanceToCeiling:job.topMm, CeilingHeight:job.ceilingMm, ElementCount:1};
const oldMesh = Buffer.from(header(job)+'"Model::element_1", "Mesh"');
assert.throws(()=>verifyPair(old,step(props),oldMesh),/dimensions/);
props.CompositionSize = [job.lengthMm,job.widthMm,job.heightMm].join(' × ')+' mm';
assert.equal(verifyPair(old,step(props),oldMesh).elementCount,1);
assert.throws(()=>verifyPair(old,step(props),Buffer.from(header(job)+'"Model::p3148_0_1", "Mesh"')),/counts/);
console.log('Custom export: 16 packed kits, legacy path and mismatched pairs checked.');
