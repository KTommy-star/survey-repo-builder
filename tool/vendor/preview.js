(function search(root) {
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
})(document)