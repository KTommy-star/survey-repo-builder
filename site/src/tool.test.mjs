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

import { extractSummary } from '../tool/excerpt.js'
test('summary excludes sidebar, next heading and small print', () => {
  const row = (text, size = 10) => ({ text, size })
  const start = [row('By A'), row('Summary', 14), row('A measure-'), row('ment of light.')]
  for (const end of [row('Next topic', 14), row('footer', 8), row('Keywords: examples')])
    assert.equal(extractSummary([...start, end]).abstract, 'A measurement of light.')
  assert.equal(extractSummary([row('Summary of other work'), row('Another topic entirely.')]), null)
  assert.equal(
    extractSummary([row('摘 要：我们用三个样本测试'), row('不同字号的可读性。'), row('关键词：图')]).abstract,
    '我们用三个样本测试不同字号的可读性。',
  )
})
