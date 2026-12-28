const html = (value) =>
  String(value).replace(
    /[&<>"']/g,
    (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c],
  )
const md = (value) =>
  String(value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/[\\\x60*_{}[\]()#+.!|~$-]/g, '\\$&')
    .replace(/\r?\n/g, '<br>')
const palettes = {
  press: ['#f9f8f3', '#182442', '#8c4830', '#aa6846', '#f1eeea', '#fbad83'],
  ink: ['#f4f7fd', '#15294c', '#184995', '#365aaf', '#e5eeff', '#92bbff'],
  forest: ['#f3f8f0', '#183e34', '#18664f', '#338970', '#e4f5e6', '#84dcbd'],
}

export function search(root) {
  const query = root.querySelector('#search')
  if (!query) return
  const group = root.querySelector('#category'),
    count = root.querySelector('#found')
  const rows = [...root.querySelectorAll('tbody tr')].map((node) => ({
    node,
    words: node.textContent.toLowerCase(),
    category: node.dataset.group,
  }))
  function filter() {
    const term = query.value.trim().toLowerCase()
    let visible = 0
    for (const { node, words, category } of rows) {
      node.hidden = !words.includes(term) || (!!group.value && category !== group.value)
      if (!node.hidden) visible++
    }
    count.textContent = visible + ' / ' + rows.length
  }
  query.oninput = group.onchange = filter
  root.querySelector('#reset').onclick = () => {
    query.value = group.value = ''
    filter()
    query.focus()
  }
  filter()
}

function table(rows) {
  if (!rows.length) return ''
  const options = [...new Set(rows.map((r) => r.group).filter(Boolean))]
    .map((g) => '<option>' + html(g) + '</option>')
    .join('')
  return (
    '<section><h2>证据表</h2><div class="search"><input id="search" type="search" aria-label="检索条目" placeholder="按标题、年份或分类检索"><select id="category" aria-label="分类"><option value="">全部分类</option>' +
    options +
    '</select><button id="reset">重置</button><output id="found" aria-live="polite"></output></div>' +
    '<table><thead><tr><th>年份</th><th>标题</th><th>分类</th></tr></thead><tbody>' +
    rows
      .map(
        (r) =>
          '<tr data-group="' +
          html(r.group) +
          '"><td>' +
          html(r.year || '—') +
          '</td><td>' +
          (r.url
            ? '<a href="' + html(r.url) + '" rel="noreferrer">' + html(r.title) + ' ↗</a>'
            : html(r.title)) +
          '</td><td>' +
          html(r.group || '—') +
          '</td></tr>',
      )
      .join('') +
    '</tbody></table></section>'
  )
}

export function website(data, previews = null) {
  const [paper, ink, accent, rule, light, highlight] = palettes[data.style]
  const title = html(data.title)
  const intro = html(data.deck || data.abstract)
  const styles = [
    ':root{color-scheme:light dark;--bg:' +
      paper +
      ';--ink:' +
      ink +
      ';--accent:' +
      accent +
      ';--rule:' +
      rule +
      ';--display:' +
      (data.style === 'press' ? 'Georgia,"Songti SC",serif' : 'system-ui,sans-serif') +
      '}',
    '@media(prefers-color-scheme:dark){:root{--bg:#101822;--ink:' +
      light +
      ';--accent:' +
      highlight +
      ';--rule:' +
      highlight +
      '}}',
    '*{box-sizing:border-box} body{margin:auto;width:min(92%,960px);padding:clamp(18px,4vw,50px) 0 60px;background:var(--bg);color:var(--ink);font:16px/1.7 system-ui,"PingFang SC",sans-serif;overflow-wrap:anywhere}',
    'header{display:flex;align-items:center;gap:14px;flex-wrap:wrap;border-top:4px solid var(--rule);padding:12px 0;color:var(--accent);font-weight:700;font-size:14px}header span:last-child{margin-left:auto}',
    'h1,h2{font-family:var(--display);line-height:1.14;text-wrap:balance}h1{font-size:clamp(29px,6.6vw,66px);letter-spacing:-.035em;margin:clamp(20px,4vw,48px) 0 18px}h2{font-size:clamp(23px,3.4vw,36px);margin:0 0 20px}',
    'section{border-top:1px solid var(--rule);margin-top:34px;padding-top:25px}.lead{font-size:clamp(18px,2.6vw,26px);line-height:1.6}.by{color:var(--accent);font-size:15px;font-weight:600}',
    'p{white-space:pre-line}a{color:var(--accent);text-underline-offset:4px}figure{margin:28px auto}img{display:block;width:100%;height:auto;background:white}figcaption{font-size:14px;margin-top:6px}',
    'input,select,button{font:inherit;min-width:0;max-width:100%;padding:7px 11px;color:inherit;background:var(--bg);border:1px solid var(--rule);border-radius:6px}input{flex:1 0 174px}select{max-width:55%}button{cursor:pointer}output{font-variant-numeric:tabular-nums}.search{display:flex;gap:8px;flex-wrap:wrap;align-items:center;font-size:14px}',
    'table{margin-top:18px;width:100%;border-collapse:collapse;text-align:left;table-layout:fixed;font-size:15px}td,th{padding:11px 6px 11px 0;vertical-align:top;border-bottom:1px solid color-mix(in srgb,var(--ink) 18%,transparent)}th:first-child{width:58px}th:last-child{width:26%}',
    '@media print{body{width:100%;color:black;background:white}.search{display:none}tr,figure{break-inside:avoid}tr[hidden]{display:table-row}}',
  ].join('\n')
  return [
    '<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
    '<title>' +
      title +
      '</title><meta name="description" content="' +
      html((data.deck || data.abstract).slice(0, 210)) +
      '">',
    data.siteURL ? '<link rel="canonical" href="' + html(data.siteURL) + '">' : '',
    '<meta name="twitter:card" content="summary_large_image"><meta property="og:image" content="' +
      html(data.siteURL ? new URL('share.png', data.siteURL).href : 'share.png') +
      '">',
    '<meta property="og:title" content="' + title + '"><meta name="citation_title" content="' + title + '">',
    data.year ? '<meta name="citation_publication_date" content="' + data.year + '">' : '',
    '<style>' + styles + '</style></head><body>',
    '<header><span>' +
      html(data.kind) +
      '</span><span>' +
      html(data.year) +
      '</span><span>' +
      (data.rows.length ? data.rows.length + ' 条记录' : '') +
      '</span></header>',
    '<main><h1>' + title + '</h1>',
    data.authors ? '<p class="by">' + html(data.authors) + '</p>' : '',
    '<p class="lead">' + intro + '</p>',
    data.link && !previews ? '<a href="' + html(data.link) + '" rel="noreferrer">阅读论文 ↗</a>' : '',
    ...data.figures.map(
      (fig, i) =>
        '<figure><img loading="lazy" width="' +
        fig.width +
        '" height="' +
        fig.height +
        '" src="' +
        html(previews ? previews[i] : fig.path) +
        '" alt="' +
        html(fig.caption) +
        '"><figcaption>' +
        html(fig.caption) +
        '</figcaption></figure>',
    ),
    data.abstract && data.deck ? '<section><h2>摘要</h2><p>' + html(data.abstract) + '</p></section>' : '',
    table(previews ? data.rows.map((row) => ({ ...row, url: '' })) : data.rows),
    '</main>',
    !data.rows.length
      ? ''
      : previews
        ? '<script src="vendor/preview.js"></script>'
        : '<script>(' + search.toString() + ')(document)</script>',
    '</body></html>',
  ]
    .filter(Boolean)
    .join('\n')
}

export function markdown(d) {
  const lines = [
    '# ' + md(d.title),
    '',
    [d.authors, d.year].filter(Boolean).map(md).join(' · '),
    '',
    '> **TL;DR**　' + md(d.deck || d.abstract),
    '',
  ]
  if (d.link) lines.push('[论文](' + d.link + ')', '')
  if (d.figures.length) for (const f of d.figures) lines.push('![' + md(f.caption) + '](' + f.path + ')', '')
  if (d.deck && d.abstract) lines.push('## 摘要', '', md(d.abstract), '')
  if (d.rows.length) {
    lines.push(
      '## 证据表',
      '',
      '共 ' +
        d.rows.length +
        ' 条记录。完整内容见 [证据表 CSV](data/evidence.csv) 和 [数据文件](data/project.json)。',
      '',
      '| 年份 | 标题 | 分类 |',
      '| --- | --- | --- |',
    )
    for (const r of d.rows.slice(0, 100))
      lines.push(
        '| ' +
          (r.year || '—') +
          ' | ' +
          (r.url ? '[' + md(r.title) + '](' + r.url + ')' : md(r.title)) +
          ' | ' +
          md(r.group || '—') +
          ' |',
      )
    if (d.rows.length > 100) lines.push('', '上表列出前 100 条。')
  }
  lines.push('', '## 查看项目', '', '在浏览器中打开 [index.html](index.html) 即可阅读。', '')
  if (!d.anonymous && (d.link || d.authors)) lines.push('## Citation', '', '[引用信息](citation.bib)', '')
  lines.push('## Contributing', '', '提交更正时请附原始出处、条目名称和具体改动。', '')
  return lines.join('\n')
}
function bib(d) {
  const value = (s) => s.replace(/[{}\\]/g, '').replace(/([%&#_])/g, '\\$1')
  const fields = [
    ['title', d.title],
    ['author', d.authors],
    ['year', d.year],
    ['url', d.link],
  ]
  return (
    '@misc{paper' +
    d.year +
    ',\n' +
    fields
      .filter((f) => f[1])
      .map(([k, v]) => '  ' + k + ' = {' + value(v) + '}')
      .join(',\n') +
    '\n}\n'
  )
}
function csvCell(value) {
  // CSV is also opened in spreadsheets. Keep possible formulas literal.
  const text = /^[\s\uFEFF]*[=+@-]/u.test(value) ? "'" + value : value
  return '"' + text.replaceAll('"', '""') + '"'
}
export function files(d) {
  const output = {
    'README.md': markdown(d),
    'index.html': website(d),
    '.nojekyll': '',
    'data/project.json': JSON.stringify(d, null, 2) + '\n',
  }
  if (d.rows.length)
    output['data/evidence.csv'] =
      '\ufeffyear,title,group,url\r\n' +
      d.rows.map((r) => [r.year, r.title, r.group, r.url].map(csvCell).join(',')).join('\r\n') +
      '\r\n'
  if (!d.anonymous && (d.link || d.authors)) output['citation.bib'] = bib(d)
  if (d.figures.length)
    output['docs/figure-integrity.md'] = [
      '# 原图登记',
      '',
      ...d.figures.flatMap((f) => [
        '## ' + md(f.caption),
        '',
        '文件　' + f.path,
        '',
        '来源与许可　' + md(f.credit),
        '',
        'SHA-256　' + f.sha256,
        '',
      ]),
    ].join('\n')
  return output
}
