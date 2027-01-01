// Run from the package root after building. Optionally compare with the official site products.jsonl.
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {strict as assert} from 'node:assert';
import {compositionCard,searchCompositions,buildConfiguratorLink} from '../dist/catalog.js';
import {LANGS} from '../dist/data.js';
import {SERVER_VERSION} from '../dist/server.js';
const read=f=>JSON.parse(readFileSync(f,'utf8'));
const pkg=read('package.json'),m=read('data/manifest.json'),p=read('data/products.json'),c=read('data/open-skus.json');
const counts={version:pkg.version, artifacts:m.files.length,products:p.length,exactMatches:0,translated:0,configurable:0,schemes:0,withoutCalculation:0,freeSizeLinks:0,errors:[]};
assert.equal(pkg.version,SERVER_VERSION);assert.equal(pkg.version,read('server.json').version);assert.equal(pkg.version,read('server.json').packages[0].version);
for(const q of m.files){const buf=readFileSync('data/'+q.file);assert.equal(buf.length,q.bytes);assert.equal(createHash('sha256').update(buf).digest('hex'),q.sha256)}
assert.equal(p.length,653);assert.equal(new Set(p.map(x=>x.code)).size,653);assert.equal(c.skus.length,400);
assert.deepEqual(Object.keys(read('data/guides-en.json').models).sort(),p.map(x=>x.code).sort());
if (process.argv[2]) {
  const source=readFileSync(process.argv[2],'utf8').trim().split(/\r?\n/).map(x=>JSON.parse(x));
  assert.deepEqual(source.map(x=>x.code).sort(),p.map(x=>x.code).sort());
}
for(const v of p){
  try{
    const code=v.code, expected=c.skus.includes(code), card=compositionCard(code);
    assert.equal(card.code,code);assert.equal(card.configurator.opens_with_full_calculation,expected);
    assert.equal(searchCompositions({query:code}).results[0]?.code,code,'exact code mismatch');
    counts.exactMatches++;
    for(const lang of LANGS){
      const o=compositionCard(code,lang);
      assert.equal(o.texts.lang,lang);assert(o.texts.description?.length && v.description[lang]?.length,'no description '+lang);
      assert.equal(o.pages[lang],'https://vargov.ru'+(lang==='ru'?'':'/'+lang)+'/catalog/'+code.toLowerCase(),'page '+lang);
      counts.translated++;
    }
    const l=buildConfiguratorLink({code,lang:'en'});
    if (expected){assert.equal(new URL(l.url).searchParams.get('sku'),code); counts.configurable++;}
    else{assert(l.error && !l.url);counts.withoutCalculation++;}
    if (card.guide.mode === 'free') {
      const sizes = card.guide.sizes.available;
      const url = new URL(buildConfiguratorLink({code, lengthMm:3000, widthMm:2200, heightMm:1000, sizes}).url);
      const axis = c.series[code].sh ? 'sh' : 'sd';
      assert.equal(url.searchParams.get(axis), c.series[code][axis].join(','));
      // A display label does not always equal a URL parameter (e.g. paired elements).
      for (const [i, label] of sizes.entries()) {
        const pick = buildConfiguratorLink({code, lengthMm:3000, widthMm:2200, heightMm:1000, sizes:[label]});
        assert.equal(new URL(pick.url).searchParams.get(axis), String(c.series[code][axis][i]), code+' '+label);
        counts.singleSizeLinks = (counts.singleSizeLinks ?? 0) + 1;
      }
      counts.freeSizeLinks++;
    }
    if(card.configurator.mount_scheme_1to1)counts.schemes++;
  }catch(error){counts.errors.push([v.code,error.message]);}
}
console.log(JSON.stringify({...counts,errors:counts.errors.slice(0,5),totalErrors:counts.errors.length},null,2));
assert.equal(counts.errors.length,0);assert.equal(counts.translated,5224);assert.equal(counts.configurable,400);assert.equal(counts.schemes,388);
assert.equal(counts.freeSizeLinks,379);
