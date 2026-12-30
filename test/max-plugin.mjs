import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {Client} from '@modelcontextprotocol/sdk/client/index.js';
import {StdioClientTransport} from '@modelcontextprotocol/sdk/client/stdio.js';
import {pluginGuide} from '../dist/maxPluginGuide.js';
import {maxTopics} from '../dist/maxGuideCore.js';

const read = file => readFileSync(new URL('../'+file,import.meta.url),'utf8');
const index = JSON.parse(read('data/max-plugin-index.json'));
const guide = JSON.parse(read('data/max-plugin-guide.json'));
const additions = JSON.parse(read('integrations/3ds-max/catalog24.json'));
assert.equal(new Set(additions.map(x=>x.code)).size,24);
assert.equal(additions.reduce((n,row)=>n+row.variants.length,0),254);
assert.equal(additions.reduce((n,row)=>n+row.gallery_total,0),260);
for (const row of additions) {
  assert.equal(row.authors,row.variants.length);
  assert.equal(new Set(row.variants.map(v=>v.id)).size,row.authors);
  for (const lang of ['ru','en']) {
    assert(pluginGuide('new24',lang).text.includes(row.code));
    for (const edition of ['full','3ddd']) for (const v of row.variants) {
      const [item]=pluginGuide('authors',lang,row.code,edition,v.id).items;
      assert(item.known && !item.availableInEdition && item.preset===null && !item.presetIds.length);
      assert.equal(item.localPreview.publicDownload,false);
      assert.deepEqual(item.localPreview.preset,v);
      assert.equal(item.localPreview.anchor,row.anchor);
      assert(item.text.includes('Beta 13') && item.text.includes('Beta 15') && item.text.includes(row.urls[lang]));
    }
    assert.equal(pluginGuide('authors',lang,row.code,'full','bad-id').items[0].localPreview.preset,null);
  }
}
assert.equal(pluginGuide('new24','ru','LC0635-9').items[0].known,false);
assert.match(pluginGuide('new24','ru','LC0621-1','full','10002-amber').text,/янтарный/);
assert.match(pluginGuide('new24','en','LC0621-1','full','10002').text,/white/);
assert.deepEqual(Object.keys(index).sort(),JSON.parse(read('data/products.json')).map(p=>p.code).sort());
assert.deepEqual(guide.sections.map(p=>p.id).sort(),maxTopics.filter(t=>t!=='all').sort());
for(const lang of ['ru','en']) {
  const doc=read('integrations/3ds-max/GUIDE-'+lang.toUpperCase()+'.md');
  for(const sec of guide.sections) {
    assert(doc.includes('id="'+sec.id+'"') && doc.includes(sec[lang].title),sec.id);
    for (const step of sec[lang].steps) assert(doc.includes(step),sec.id);
  }
  assert(doc.includes(guide.meta.sha256));
}
assert.equal(Object.values(index).filter(item=>item.authors>0).length,214);
assert.equal(Object.values(index).filter(item=>item.compactAuthors>0).length,213);
assert.equal(pluginGuide('authors','ru','LC0487','full','10004').items[0].preset.count,182);
assert.equal(pluginGuide('authors','ru','LC0487','3ddd','10004').items[0].preset,null);
assert.equal(pluginGuide('authors','en','LC0488','full','10004').items[0].preset,null);
assert.deepEqual(pluginGuide('authors','en','LC0488','3ddd').items[0].presetIds,['6']);
let checked=0;
for(const lang of ['ru','en']) {
  const msg=pluginGuide('editions',lang).text
  assert.ok(msg.includes(lang==='ru'?'1 200':'1,200'))
  assert.ok(msg.includes(lang==='ru'?'2 512':'2,512'))
  assert.ok(!msg.includes('3ddd Edition Beta 9'))
  for (const [sku, start, current] of [['LC0487', 0, 20], ['LC0488', 1, 10]]) {
    const item = pluginGuide('authors',lang,sku,'3ddd','10000').items[0]
    assert.equal(item.presetIds.length,start)
    assert.equal(item.authors,current)
    assert(item.text.includes(guide.meta.release + ' — ' + current + '.'))
    if (sku==='LC0487') {
      assert.equal(item.preset,null)
      assert(item.text.includes('Beta 11'))
      assert.equal(pluginGuide('authors',lang,sku,'full','10000').items[0].preset.id,'10000')
    }
  }
  const phrase=(key,ru,en)=>assert(pluginGuide(key,lang).text.includes(lang==='ru'?ru:en),key)
  phrase('rotation','−360°','−360°')
  phrase('pdf','К параметрам','Back to settings')
  phrase('tools','Ссылка из конфигуратора','Link from configurator')
  phrase('replace','выбор новой точки скрыт','point picker is hidden')
  phrase('update','Текущая полная версия','current full version')
  const [code,entry]=Object.entries(index).find(([,item])=>item.variants?.some(v=>!v.compact))
  const id=entry.variants.find(v=>!v.compact).id
  const [starter]=pluginGuide('authors',lang,code,'3ddd',id).items
  assert.equal(starter.preset,null)
  assert.ok(starter.text.includes(lang==='ru'?'после бесплатного обновления':'after the free gallery update'))
  assert.equal(pluginGuide('authors',lang,code,'full',id).items[0].preset.id,id)
  assert.ok(pluginGuide('authors',lang,code,'3ddd','no-such-id').items[0].text.includes(lang==='ru'?'нет в галерее':'not in the gallery'))
}
for(const edition of ['full','3ddd']) {
  let total=0, available=0;
  for(const [code,item] of Object.entries(index)) {
    const [out]=pluginGuide('authors','en',code.toLowerCase(),edition).items;
    assert.equal(out.code,code);
    assert.equal(out.presetIds.length,edition==='3ddd'?item.compactAuthors:item.authors,code);
    total+=out.presetIds.length;
    available+=Number(out.availableInEdition);
    for(const preset of item.variants||[]) {
      const [selected]=pluginGuide('authors','ru',code,edition,preset.id).items;
      assert.deepEqual(selected.preset,edition==='full'||preset.compact?preset:null,code);
      checked++;
    }
  }
  assert.equal(total,edition==='3ddd'?1200:2512);
  assert.equal(available,449);
}
const client = new Client({name:'max-plugin-test',version:'1'});
const transport=new StdioClientTransport({command:process.execPath,args:[fileURLToPath(new URL('../dist/index.js',import.meta.url))],stderr:'inherit'});
async function call(args) {
  const r=await client.callTool({name:'max_plugin_guide',arguments:args});
  assert(!r.isError, r.content[0].text);
  return JSON.parse(r.content[0].text);
}
try{
  await client.connect(transport);
  const {tools}=await client.listTools();
  assert(tools.find(t=>t.name==='max_plugin_guide')?.annotations.readOnlyHint);
  const {resources}=await client.listResources();
  for(const lang of ['ru','en']) {
    const hub=await client.readResource({uri:lang==='ru'?'llms://vargov/ru':'llms://vargov'});
    assert(hub.contents[0].text.includes(guide.meta.links[lang].guide));
    assert(hub.contents[0].text.includes(guide.meta.release));
    const uri='vargov://guides/3ds-max/'+lang;
    assert(resources.some(r=>r.uri===uri));
    const {contents}=await client.readResource({uri});
    for (const topic of maxTopics) {
      const reply=await call({lang,topic});
      assert.equal(reply.topic,topic);
      assert.equal(reply.lang,lang);
      assert.deepEqual(reply.sections,topic==='all'?guide.sections.map(s=>s.id):[topic]);
      assert.equal(reply.release.release,guide.meta.release);
      assert.equal(reply.release.sha256,guide.meta.sha256);
      assert.equal(reply.source,guide.meta.links[lang].guide+(topic==='all'?'':'#'+topic));
      assert(contents[0].text.includes(reply.text));
      assert(reply.text.length>90);
    }
  }
  assert.equal(guide.meta.release,'Beta 13');
  assert.equal(guide.sections.length,29);
  const amber=await call({topic:'new24',code:'LC0621-1',lang:'ru',variant:'10002-amber'});
  assert.equal(amber.items[0].localPreview.preset.id,'10002-amber');
  assert.equal(amber.items[0].availableInEdition,false);
  assert.equal(guide.meta.bytes,419402466);
  assert.equal(guide.meta.sha256,'5e90b4cf2a45e2524562e7ad91adba24a9aa8a94472f61cedd13694e1ddac868');
  assert.equal(guide.meta.zip,'https://vargov.ru/models/3ds-max/beta.13/Vargov-3D-Setup.zip');
  for (const [topic,ru,en] of [
    ['tools','первую композицию','first composition'],
    ['catalog','сердечко','heart'],
    ['project','Сохранить названия','Save names'],
    ['replace','Заменить на месте','Replace in place'],
    ['placement','Композиция в сцене','Composition in scene'],
    ['floor','Фиксировать высоту низа','Lock bottom height'],
    ['links','Ссылка из конфигуратора','Link from configurator'],
    ['viewport','контур','outline'],
    ['pdf','Весь проект','Entire project'],
    ['quote','Спецификация и стоимость','Specification and pricing'],
    ['troubleshooting','Отменить','Cancel']
  ]) {
    for(const [lang,expected] of [['ru',ru],['en',en]]) {
      const result=await call({topic,lang});
      assert(result.text.includes(expected),topic+' '+expected);
      assert.equal(result.links.compact,'https://'+(lang==='ru'?'3ddd.ru':'3dsky.org')+'/3dmodels/show/vargov-r-design-dlia-3ds-max-2020-2027-corona');
    }
  }
  const preset=await call({topic:'replace',lang:'ru',code:'LC0172',variant:'0'});
  assert.equal(preset.items[0].preset.count,56);
  assert.equal(preset.items[0].presetIds.length,7);
  assert.equal((await call({topic:'replace',lang:'en',code:'LC0264'})).items[0].presetIds.length,10);
  const lamps=await call({topic:'g4',lang:'ru',code:'LC0260'});
  assert(lamps.items[0].g4 && lamps.items[0].sizes.includes('H300'));
  assert.match(lamps.text,/Изменить выбранную/);
  assert.match(lamps.text,/Применить/);
  assert.deepEqual((await call({code:'lc0525',lang:'ru'})).items[0].g4Sizes,['H150']);
  assert.equal((await call({code:'LC9999'})).items[0].known,false);
  assert((await client.callTool({name:'max_plugin_guide',arguments:{variant:'1'}})).isError);
}finally{await client.close()}
console.log('3ds Max guide passed for 2 languages, 653 codes and '+checked+' preset/edition checks.');
