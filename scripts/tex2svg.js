// tex2svg.js — compile a JSON map of LaTeX snippets to MathJax SVG (vector, currentColor).
//
//   npm install mathjax-full@3        (once, next to this script or anywhere on NODE_PATH)
//   node tex2svg.js formulas.json out.json
//
// Input : {"key": {"tex": "\\Delta_t = ...", "display": false, "label": "delta t ..."}, ...}
// Output: {"key": {"tex", "display", "label", "svg"}}  — svg uses fill="currentColor", ids MJX-n-*.
// Convert every formula through ONE MathJax document so ids stay unique across the page.
require('mathjax-full/js/util/entities/all.js');
const {mathjax} = require('mathjax-full/js/mathjax.js');
const {TeX} = require('mathjax-full/js/input/tex.js');
const {SVG} = require('mathjax-full/js/output/svg.js');
const {liteAdaptor} = require('mathjax-full/js/adaptors/liteAdaptor.js');
const {RegisterHTMLHandler} = require('mathjax-full/js/handlers/html.js');
const {AllPackages} = require('mathjax-full/js/input/tex/AllPackages.js');
const fs = require('fs');

if (process.argv.length < 4) {
  console.error('usage: node tex2svg.js formulas.json out.json');
  process.exit(2);
}
const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const tex = new TeX({packages: AllPackages});
const svg = new SVG({fontCache: 'local'});
const doc = mathjax.document('', {InputJax: tex, OutputJax: svg});

const defs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = {};
for (const [key, d] of Object.entries(defs)) {
  const node = doc.convert(d.tex, {display: !!d.display, em: 16, ex: 8, containerWidth: 1400});
  let html = adaptor.innerHTML(node);
  const i = html.indexOf('<svg');
  if (i > 0) html = html.slice(i);
  html = html.replace(/<mjx-container[^>]*>|<\/mjx-container>/g, '');
  out[key] = {tex: d.tex, display: !!d.display, label: d.label || key, svg: html};
}
fs.writeFileSync(process.argv[3], JSON.stringify(out));
console.log('converted ' + Object.keys(out).length + ' formulas -> ' + process.argv[3]);
