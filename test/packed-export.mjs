// Fixed inputs from verified configurator exports, independent of the live catalogue.
// Repeated roles denote separate finishes.
import assert from 'node:assert/strict';
import { exportSchema, prepareRequest, verifyPair } from '../dist/export.js';

// Zone L/W/H in mm, elements, mounts, requested sizes, IFC size parameter.
const cases = {
  LC0557: [1400,900,1000,125,236,['Ø300','L150'], '150,300'],
  LC0632: [1400,900,1100,18,18,['H300','H350','H400','H450'], '300,350,400,450'],
  LC0633: [1400,900,1000,28,28,['H300','H350','H400'], '300,350,400'],
  LC0634: [1400,900,1000,53,53,['H200','H250','H300'], '200,250,300'],
  LC0635: [1400,900,1000,62,62,['H250'], '250'],
  LC0636: [1400,900,1000,42,42,['L150','L250'], '150,250'],
  LC0637: [1400,900,1100,82,82,['H300','H350','H400','H450'], '300,350,400,450'],
  LC0638: [1400,900,1000,38,38,['H150','H200','H250','H300'], '150,200,250,300'],
  LC0639: [1400,900,1000,97,97,['H200','H150'], '200,150'],
  LC0640: [1400,900,1000,116,116,['H250'], '250'],
  LC0641: [1400,900,1000,35,105,['L150','L200','L250','L300'], '150,200,250,300'],
  LC0642: [1600,1100,1200,87,87,['H400','H450','H500','H550'], '400,450,500,550'],
  LC0643: [1400,900,1000,204,204,['H100','L150','L50'], '50,100,150'],
  LC0644: [1400,900,1000,26,52,['L250','L300','L350'], '250,300,350'],
  LC0645: [1400,900,1000,74,74,['H250'], '250'],
  LC0646: [1400,900,1000,215,215,['H250','H300','H350'], '250,300,350'],
};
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
assert.deepEqual(Object.keys(cases), Object.keys(kits));
for (const [code,groups] of Object.entries(kits)) {
  const [lengthMm,widthMm,heightMm,elements,mounts,sizes,sh] = cases[code];
  const ceilingMm = heightMm + 2600;
  const params = new URLSearchParams({
    sku:code, w:String(lengthMm), l:String(widthMm), h:String(heightMm),
    ceil:String(ceilingMm), top:'300', form:'cube', sh, bdn:String(elements),
  });
  const row = {
    sku:code, lengthMm, widthMm, heightMm, elements, mounts, sizes, ceilingMm,
    topMm:300, form:'cube', density:'medium', ifcElementCount:code==='LC0645' ? 222 : elements,
    url:'https://configurator.vargov.ru/?'+params, code:code+'-TEST',
  };
  const request = requestFor(row);
  assert.equal(request.url.searchParams.get('step'),'3d');
  assert.equal(request.url.searchParams.has('export'),false);
  const properties = {
    ArticleCode:code, ConfigurationCode:row.code, ConfigurationUrl:row.url,
    CeilingHeight:row.ceilingMm, ClearanceToCeiling:row.topMm, ElementCount:row.ifcElementCount,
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
const old = requestFor({
  sku:'LC0631',lengthMm:2800,widthMm:1600,heightMm:2300,ceilingMm:6200,topMm:600,
  form:'cascade',density:'airy',sizes:['L200','L300'],
});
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
