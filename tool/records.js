import { clean } from './latex.js'

export function link(input) {
  const s = input.trim().replace(/^doi:\s*/i, '')
  if (!s) return ''
  const value = /^10\.\d{4,9}\//.test(s) ? 'https://doi.org/' + s : s
  let url
  try {
    url = new URL(value)
  } catch {}
  if (
    !url ||
    !['https:', 'http:'].includes(url.protocol) ||
    url.username ||
    url.password ||
    /[\x00-\x20]/.test(value)
  )
    throw Error('请使用完整的 http(s) 网址或 DOI。')
  return url.href.replaceAll('(', '%28').replaceAll(')', '%29')
}

export function records(input, anonymous = false) {
  const rows = []
  for (const [i, line] of input.split(/\r?\n/).entries()) {
    if (!line.trim()) continue
    const values = line.split(line.includes('\t') ? '\t' : '|').map((s) => s.trim())
    if (values.length === 1) values.unshift('')
    const [year, title, group = '', url = ''] = values
    if (!title || values.length > 4 || (year && !/^\d{4}$/.test(year)))
      throw Error('证据表第 ' + (i + 1) + ' 行格式不完整。请按年份、标题、分类、网址的顺序填写。')
    try {
      rows.push({ year, title, group, url: anonymous ? '' : link(url) })
    } catch {
      throw Error('证据表第 ' + (i + 1) + ' 行的网址或 DOI 格式有误。')
    }
    if (rows.length > 1200) throw Error('证据表最多支持 1200 行。')
  }
  return rows
}

export function linesFor(rows) {
  return rows
    .map((row) =>
      [row.year, row.title, row.group, row.url]
        .map((v) =>
          String(v || '')
            .replace(/[\t\r\n]/g, ' ')
            .trim(),
        )
        .join('\t'),
    )
    .join('\n')
}

function csv(text, separator) {
  const rows = []
  let row = [],
    quoted = false,
    value = ''
  for (let i = 0; i <= text.length; i++) {
    const c = text[i]
    if (c === '"') {
      if (quoted && text[i + 1] === '"') {
        value += '"'
        i++
      } else quoted = !quoted
    } else if (c == null || (!quoted && (c === separator || c === '\r' || c === '\n'))) {
      row.push(value.trim())
      value = ''
      if (c !== separator) {
        if (row.some(Boolean)) rows.push(row)
        row = []
      }
    } else value += c
  }
  if (quoted) throw Error('CSV 的引号未闭合。')
  if (!rows.length) throw Error('未找到记录。')
  const headers = rows[0].map((s) => s.toLowerCase())
  const order = [
    /^(year|年份|年)$/,
    /^(title|paper|论文|标题|题名)$/,
    /^(group|type|category|venue|分类|类别)$/,
    /^(link|url|doi|链接|网址)$/,
  ].map((re) => headers.findIndex((s) => re.test(s)))
  const named = order[1] >= 0
  return rows.slice(named ? 1 : 0).map((values) => {
    const [year, title, group, url] = named ? order.map((i) => values[i] || '') : values
    if (!named && values.length > 4) throw Error('CSV 需要四列，或使用 year、title、group、url 列名。')
    return { year, title, group, url }
  })
}

// Read balanced braces and quoted strings; retain nested title words and commas.
function bib(text) {
  const rows = []
  const entry = /@(\w+)\s*[{(]/g
  for (let m; (m = entry.exec(text));) {
    let i = entry.lastIndex,
      depth = 1,
      quote = false
    const brace = text[i - 1] === '{'
    for (; i < text.length && depth; i++) {
      const c = text[i]
      if (c === '\\') {
        i++
        continue
      }
      if (c === '"' && depth === 1) quote = !quote
      if (quote) continue
      if (c === '{') depth++
      if ((c === '}' && (depth > 1 || brace)) || (c === ')' && depth === 1 && !brace)) depth--
    }
    if (depth) throw Error('BibTeX 条目的括号未闭合。')
    const body = text.slice(entry.lastIndex, i - 1)
    entry.lastIndex = i
    if (/^(comment|preamble|string)$/i.test(m[1])) continue
    const fields = {}
    const field = /,\s*(title|year|date|url|doi|journal|booktitle|keywords)\s*=\s*/gi
    for (let f; (f = field.exec(body));) {
      const start = field.lastIndex,
        c = body[start]
      let end = start
      if (c === '{' || c === '"') {
        let n = 1
        for (end = start + 1; end < body.length && n; end++) {
          if (body[end] === '\\') {
            end++
            continue
          }
          if (c === '{' && body[end] === '{') n++
          if (body[end] === (c === '{' ? '}' : '"')) n--
        }
      } else while (end < body.length && body[end] !== ',') end++
      fields[f[1].toLowerCase()] = body
        .slice(start, end)
        .replace(/^[{"]|[}"]$/g, '')
        .trim()
      field.lastIndex = end
    }
    if (!fields.title) throw Error('BibTeX 有条目缺少 title，请检查源文件。')
    rows.push({
      title: clean(fields.title),
      year: (fields.year || fields.date || '').slice(0, 4),
      group: clean(fields.journal || fields.booktitle || ''),
      url: (fields.url || fields.doi || '').replace(/\\([_&%])/g, '$1'),
    })
  }
  return rows
}
export function importRecords(text, ext) {
  const rows = ext === 'bib' ? bib(text) : csv(text, ext === 'tsv' ? '\t' : ',')
  if (!rows.length) throw Error('没有识别到论文记录。')
  const value = linesFor(rows)
  if (value.length > 180000) throw Error('记录过长，请缩短到 18 万字以内。')
  records(value)
  return value
}
