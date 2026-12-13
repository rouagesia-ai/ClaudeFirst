// IndexNow : prévient Bing (et les autres moteurs IndexNow) des pages modifiées
// à chaque mise en ligne de production. Gratuit, sans compte.
// La clé est publique par conception : elle est servie à https://rouagesia.com/9415a66014cedff9dac22fd49569dd08.txt
const fs = require('fs');
const path = require('path');
const crypto = require('crypto');

const KEY = '9415a66014cedff9dac22fd49569dd08';
const HOST = 'rouagesia.com';
const BASE = 'https://' + HOST;
const CACHE_FILE = '.indexnow-hashes.json';

function htmlFiles(dir, root = dir, out = []) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) htmlFiles(p, root, out);
    else if (e.name.endsWith('.html')) out.push(path.relative(root, p));
  }
  return out;
}

function toUrl(rel) {
  let u = '/' + rel.split(path.sep).join('/');
  u = u.replace(/index\.html$/, '').replace(/\.html$/, '');
  return BASE + u;
}

let changed = [];

module.exports = {
  async onPostBuild({ constants, utils }) {
    try {
      await prepare(constants, utils);
    } catch (e) {
      // Ne jamais faire échouer un déploiement pour IndexNow
      changed = [];
      console.log('IndexNow : préparation impossible (' + (e && e.stack || e) + ')');
    }
  },

  async onSuccess() {
    try {
      await send();
    } catch (e) {
      console.log('IndexNow : envoi impossible (' + (e && e.message || e) + ')');
    }
  },
};

async function prepare(constants, utils) {
    const dir = constants.PUBLISH_DIR;
    const sitemap = fs.readFileSync(path.join(dir, 'sitemap.xml'), 'utf8');
    const inSitemap = new Set([...sitemap.matchAll(/<loc>(.*?)<\/loc>/g)].map((m) => m[1]));
    const now = {};
    for (const rel of htmlFiles(dir)) {
      const url = toUrl(rel);
      if (!inSitemap.has(url)) continue; // seulement les pages indexables
      now[url] = crypto.createHash('sha1').update(fs.readFileSync(path.join(dir, rel))).digest('hex');
    }
    let before = {};
    if (await utils.cache.restore(CACHE_FILE)) {
      try { before = JSON.parse(fs.readFileSync(CACHE_FILE, 'utf8')); } catch (e) { before = {}; }
    }
    changed = Object.keys(now).filter((u) => now[u] !== before[u]);
    fs.writeFileSync(CACHE_FILE, JSON.stringify(now));
    await utils.cache.save(CACHE_FILE);
    console.log('IndexNow : ' + changed.length + ' page(s) modifiée(s)');
}

async function send() {
    if (process.env.CONTEXT !== 'production') {
      console.log('IndexNow : pas en production, rien envoyé');
      return;
    }
    if (!changed.length) return;
    try {
      const res = await fetch('https://api.indexnow.org/indexnow', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json; charset=utf-8' },
        body: JSON.stringify({ host: HOST, key: KEY, keyLocation: BASE + '/' + KEY + '.txt', urlList: changed.slice(0, 10000) }),
      });
      console.log('IndexNow : ' + changed.length + ' URL envoyée(s), réponse ' + res.status);
    } catch (e) {
      console.log('IndexNow : envoi impossible (' + e.message + ')');
    }
}
