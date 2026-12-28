// A social card uses only public fields and never modifies a research figure.
export async function share(data) {
  const canvas = document.createElement('canvas')
  canvas.width = 1200
  canvas.height = 630
  const c = canvas.getContext('2d')
  const [paper, ink, accent] = {
    press: ['#f9f8f3', '#182442', '#8c4830'],
    ink: ['#f4f7fd', '#15294c', '#184995'],
    forest: ['#f3f8f0', '#183e34', '#18664f'],
  }[data.style]
  c.fillStyle = paper
  c.fillRect(0, 0, 1200, 630)
  c.fillStyle = accent
  c.fillRect(64, 66, 1072, 8)
  c.font = '600 32px sans-serif'
  c.fillText([data.kind, data.year].filter(Boolean).join('  /  '), 68, 140)
  c.fillStyle = ink
  c.font = 'bold 72px ' + (data.style === 'press' ? 'Georgia, serif' : 'sans-serif')
  const lines = []
  let line = ''
  for (const ch of data.title) {
    if (c.measureText(line + ch).width > 1048) {
      lines.push(line)
      line = ''
    }
    line += ch
  }
  if (line) lines.push(line)
  if (lines.length > 4) lines[3] = Array.from(lines[3]).slice(0, -2).join('') + '…'
  lines.slice(0, 4).forEach((text, i) => c.fillText(text, 64, 254 + i * 86))
  c.fillStyle = accent
  c.fillRect(64, 562, 1072, 2)
  const blob = await new Promise((resolve) => canvas.toBlob(resolve, 'image/png'))
  return new Uint8Array(await blob.arrayBuffer())
}
