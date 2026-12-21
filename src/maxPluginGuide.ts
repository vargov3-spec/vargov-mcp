import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { DATA_DIR } from './data.js';
import { maxGuide, type MaxTopic } from './maxGuideCore.js';

const read = (name: string) => JSON.parse(readFileSync(join(DATA_DIR,name),'utf8'));
const manual = read('max-plugin-guide.json');
const index = read('max-plugin-index.json');

export function pluginGuide(topic: MaxTopic, lang: 'ru' | 'en', code?: string, edition?: '3ddd' | 'full', variant?: string) {
  return maxGuide(manual,index,lang,topic,code ? [code] : [],edition,variant);
}
