import { share } from './share.js'
import { $, fileInput, notify, download } from './ui.js'
import { importRecords, records, linesFor, link } from './records.js'
import { website, files, markdown } from './publish.js'
import { latex } from './latex.js'

const demo = {
  kind: '综述',
  style: 'press',
  title: '从纸面到屏幕',
  year: '',
  deck: '怎样让同一张图在单栏、跨栏和小屏上都清楚易读？',
  abstract:
    '这是一份虚构的项目示例。它把科研配图的阅读过程拆为尺寸测量、标签排版和显示检查，展示如何组织综述与相关条目。请在发布前换成自己的资料。',
  entries:
    ' | 版心与插图的实际尺寸 | 测量 |\n | 画布单位与印刷字号换算 | 排版 |\n | 多种视口下的可读性 | 检查 |',
}
const fields = ['title', 'year', 'deck', 'abstract', 'authors', 'link', 'siteURL', 'entries']
let figures = [],
  version = 0,
  updateTimer,
  tab = 'website',
  current,
  busy = false

function populate(data) {
  version++
  for (const key of fields) $(key).value = String(data[key] || '')
  $('kind').value = ['综述', '单篇论文', '长文'].includes(data.kind) ? data.kind : '单篇论文'
  $('style').value = ['press', 'ink', 'forest'].includes(data.style) ? data.style : 'press'
  $('anonymous').checked = !!data.anonymous
  figures = []
  renderFigures()
  page('info')
  update()
}
function model() {
  const read = (id) => $(id).value.trim()
  const anonymous = $('anonymous').checked
  const data = {
    schema: 'survey-repo-builder/web-1',
    kind: read('kind'),
    style: read('style'),
    anonymous,
    title: read('title'),
    year: read('year'),
    deck: read('deck'),
    abstract: read('abstract'),
    siteURL: anonymous ? '' : link(read('siteURL')).replace(/([^/])$/, '$1/'),
    authors: anonymous ? '' : read('authors'),
    link: anonymous ? '' : link(read('link')),
    rows: records($('entries').value, anonymous),
    figures: anonymous
      ? []
      : figures.map(({ extension, width, height, caption, credit, sha256 }, i) => ({
          path: 'assets/figures/figure-' + (i + 1) + '.' + extension,
          width,
          height,
          caption: caption.trim(),
          credit: credit.trim(),
          sha256,
        })),
  }
  if (data.year && !/^\d{4}$/.test(data.year)) throw Error('年份应为四位数字，也可以留空。')
  if (anonymous) {
    const copy = [data.title, data.deck, data.abstract, ...data.rows.flatMap((r) => [r.title, r.group])].join(
      '\n',
    )
    if (/https?:\/\/|[\w.-]+@[\w.-]+\.[\w.-]+|orcid|致谢|\backnowledg(?:e)?ments?\b|\baccepted\b/i.test(copy))
      throw Error('匿名审阅中发现网址、邮箱或身份提示，请先检查标题、正文与表格。')
  }
  return data
}
function page(id) {
  if ($('anonymous').checked && id === 'pictures') id = 'info'
  document.querySelectorAll('[data-page]').forEach((b) => {
    const show = b.dataset.page === id
    b.setAttribute('aria-pressed', show)
    $(b.dataset.page).hidden = !show
  })
}
function preview(data) {
  const frame = $('website')
  if (tab === 'website')
    frame.srcdoc = website(
      data,
      data.figures.map((f, i) => figures[i].preview),
    )
  if (tab === 'readme') $('readme').value = markdown(data)
  if (tab === 'files')
    $('files').textContent = [
      ...Object.keys(files(data)),
      'share.png',
      ...data.figures.map((f) => f.path),
    ].join('\n\n')
}
function update() {
  clearTimeout(updateTimer)
  const anon = $('anonymous').checked
  $('credits').hidden = anon
  $('privacy').hidden = !anon
  document.querySelector('[data-page=pictures]').disabled = anon
  if (anon && !$('pictures').hidden) page('info')
  current = null
  let msg = ''
  try {
    const data = model()
    $('counts').textContent = data.rows.length + ' 条记录 · ' + data.figures.length + ' 张图'
    preview(data)
    if (!data.title || (!data.abstract && !data.deck)) msg = '请填写标题，以及一句话概述或摘要。'
    else if (data.figures.some((f) => !f.credit || !f.caption)) msg = '请为所有原图填写图注、来源和许可说明。'
    else if (fields.some((id) => $(id).value.length > $(id).maxLength))
      msg = '部分文字超过长度限制，请缩短后再试。'
    else current = data
  } catch (e) {
    $('counts').textContent = ''
    $('website').srcdoc = ''
    $('readme').value = $('files').textContent = ''
    msg = e.message
  }
  $('saveZip').disabled = $('saveMd').disabled = !current || busy
  $('validation').classList.toggle('warn', !!msg)
  $('validation').textContent =
    msg ||
    (anon
      ? '匿名审阅版 · 已排除作者、外链和图片，请复查文字。'
      : '文件在本机生成。请核对摘要、链接及图片授权。')
}
function schedule() {
  clearTimeout(updateTimer)
  $('saveZip').disabled = $('saveMd').disabled = true
  updateTimer = setTimeout(update, 180)
}
function renderFigures() {
  $('images').replaceChildren()
  figures.forEach((f, index) => {
    const block = document.createElement('div')
    block.className = 'stack'
    block.innerHTML =
      '<div class="between"><b></b><button class="mini">移除</button></div><img alt="原图预览"><label>图注和替代文字<input maxlength="800"></label><label>来源与许可说明<input maxlength="800" placeholder="如原稿图号、署名与使用许可"></label>'
    block.querySelector('b').textContent = '图 ' + (index + 1) + ' · ' + f.width + ' × ' + f.height
    block.querySelector('img').src = f.preview
    block.querySelector('button').onclick = () => {
      figures.splice(index, 1)
      renderFigures()
      update()
    }
    block.querySelectorAll('input').forEach((input, i) => {
      const field = i ? 'credit' : 'caption'
      input.value = f[field]
      input.oninput = () => {
        f[field] = input.value
      }
    })
    $('images').append(block)
  })
}
fileInput('figure', async (file) => {
  if (figures.length >= 6 || file.size > 12 * 1024 ** 2) throw Error('最多添加 6 张图，单图不超过 12 MB。')
  const epoch = version
  const bytes = new Uint8Array(await file.arrayBuffer())
  const extension =
    bytes[0] === 137 && bytes[1] === 80 ? 'png' : bytes[0] === 255 && bytes[1] === 216 ? 'jpg' : ''
  if (!extension) throw Error('请使用 PNG 或 JPEG。')
  const bmp = await createImageBitmap(file)
  const { width, height } = bmp
  const canvas = document.createElement('canvas')
  const scale = Math.min(1, 1024 / Math.max(width, height))
  canvas.width = Math.max(1, Math.round(width * scale))
  canvas.height = Math.max(1, Math.round(height * scale))
  canvas.getContext('2d').drawImage(bmp, 0, 0, canvas.width, canvas.height)
  bmp.close()
  const preview = canvas.toDataURL('image/webp', 0.92)
  const sha256 = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', bytes)), (n) =>
    n.toString(16).padStart(2, '0'),
  ).join('')
  if (epoch !== version || figures.length >= 6) return
  figures.push({ extension, width, height, sha256, caption: '', credit: '', preview, bytes })
  renderFigures()
  update()
})
fileInput(
  'paper',
  async (file) => {
    const epoch = ++version
    const ext = file.name.split('.').pop().toLowerCase()
    $('message').textContent = '正在本机读取…'
    try {
      let data
      if (ext === 'pdf') {
        const paper = await (await import('./paper.js')).readPaper(file)
        data = paper
      } else {
        if (file.size > 2e6) throw Error('文本文件请控制在 2 MB 内。')
        const text = await file.text()
        if (ext === 'tex') data = latex(text)
        else if (ext === 'json') {
          data = JSON.parse(text)
          if (data.schema !== 'survey-repo-builder/web-1' || !Array.isArray(data.rows))
            throw Error('请使用本工具导出的 data/project.json。')
          data.entries = linesFor(data.rows)
        } else throw Error('请选择 PDF、LaTeX 或项目 JSON。')
      }
      if (epoch !== version) return
      if (/anonymous|匿名/i.test(data.authors || '')) data.anonymous = true
      populate(data)
      $('message').textContent =
        ext === 'json'
          ? '项目已载入。原图如有需要请重新选择。'
          : !data.abstract
            ? '未能定位摘要，请粘贴原文，或填写一句话概述。'
            : (data.page ? '第 ' + data.page + ' 页 · ' + data.section + '。' : '') +
              (data.checkEnd ? '摘要结尾可能不完整，请对照下页补齐。' : '请核对标题和摘要，补齐缺失内容。')
    } catch (e) {
      if (epoch === version) $('message').textContent = e.message
    }
  },
  'drop',
)
fileInput('refs', async (file) => {
  if (file.size > 2e6) throw Error('请导入 2 MB 以内的 BibTeX 或表格。')
  const value = importRecords(await file.text(), file.name.split('.').pop().toLowerCase())
  $('entries').value = value
  update()
})
$('demo').onclick = () => {
  populate(demo)
  $('message').textContent = '这是虚构示例。导入稿件或点「新建」即可替换。'
}
$('reset').onclick = () => {
  populate({})
  $('message').textContent = '可直接填写，也可导入文件。'
  $('title').focus()
}
$('clearRefs').onclick = () => {
  $('entries').value = ''
  update()
}
$('form').oninput = (e) => {
  if (e.target.type !== 'file') e.target.id === 'anonymous' ? update() : schedule()
}
$('style').onchange = update
document.querySelectorAll('[data-page]').forEach((b) => (b.onclick = () => page(b.dataset.page)))
document.querySelectorAll('[data-tab]').forEach(
  (button) =>
    (button.onclick = () => {
      tab = button.dataset.tab
      document.querySelectorAll('[data-tab]').forEach((b) => {
        const show = b.dataset.tab === tab
        b.setAttribute('aria-pressed', show)
        $(b.dataset.tab).hidden = !show
      })
      $('mobile').disabled = tab !== 'website'
      update()
    }),
)
$('mobile').onclick = () => $('mobile').setAttribute('aria-pressed', $('window').classList.toggle('narrow'))
$('saveMd').onclick = () => {
  if (!current) return
  download('README.md', markdown(current), 'text/markdown;charset=utf-8')
  notify('图片和关联文件请使用仓库 ZIP。')
}
$('saveZip').onclick = async () => {
  update()
  if (!current || busy) return
  const data = current
  const images = data.figures.map((fig, i) => [fig.path, figures[i].bytes])
  busy = true
  $('saveZip').disabled = true
  $('saveZip').textContent = '打包中…'
  try {
    const { zipSync, strToU8 } = await import('./vendor/zip.js')
    const contents = Object.fromEntries(
      Object.entries(files(data)).map(([name, text]) => [name, strToU8(text)]),
    )
    contents['share.png'] = await share(data)
    for (const [path, bytes] of images) contents[path] = [bytes, { level: 0 }]
    if (data !== current) return notify('内容已变化，请重新下载。')
    download('paper-repository.zip', zipSync(contents), 'application/zip')
  } catch {
    notify('打包失败，请检查文件大小或网络。')
  } finally {
    busy = false
    $('saveZip').textContent = '下载仓库 ZIP ↓'
    update()
  }
}
$('demo').click()
