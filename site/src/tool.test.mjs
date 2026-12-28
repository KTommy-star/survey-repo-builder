import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { records, link, linesFor } from '../tool/records.js'
import { files } from '../tool/publish.js'
test('normalizes DOI, drops anonymous URLs and escapes HTML in output', () => {
  assert.throws(() => link('javascript:alert(1)'))
  const entries = '2025|Example paper|Group|10.1234/example'
  const rows = records(entries)
  assert.equal(rows[0].url, 'https://doi.org/10.1234/example')
  assert.equal(records(linesFor(rows), true)[0].url, '')
  const output = files({
    style: 'press',
    kind: '综述',
    title: '<script>x</script>',
    abstract: 'Sample',
    deck: '',
    authors: '',
    link: '',
    year: '2025',
    siteURL: '',
    rows,
    figures: [],
  })
  assert.match(output['data/evidence.csv'], /Example paper/)
  assert(!output['index.html'].includes('<script>x</script>'))
  assert.equal(JSON.parse(output['data/project.json']).rows.length, 1)
})
test('project links to a local tool without loading a vendor bundle on entry', () => {
  const html = (path) => readFileSync(new URL(path, import.meta.url), 'utf8')
  assert.match(html('../index.html'), /href="tool\/"/)
  const tool = html('../tool/index.html')
  assert.match(tool, /type="module" src="app.js"/)
  assert.doesNotMatch(tool, /<script[^>]+src="(?:https?:|vendor\/)/)
})
