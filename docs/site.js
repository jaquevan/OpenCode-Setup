const query = document.querySelector('#query')
const kind = document.querySelector('#kind')
const results = document.querySelector('#results')

function element(tag, text) {
  const node = document.createElement(tag)
  node.textContent = text
  return node
}

function render() {
  const words = query.value.toLowerCase().trim().split(/\s+/)
  const matches = helpers.filter(item => {
    const content = `${item.name} ${item.description} ${item.text}`.toLowerCase()
    return (!kind.value || item.kind === kind.value) && words.every(word => content.includes(word))
  })
  document.querySelector('#count').textContent = matches.length
    ? `${matches.length} of ${helpers.length} helpers · Open a helper to view instructions`
    : 'No results. Try fewer words or select All types.'
  results.replaceChildren(...matches.map(item => {
    const card = document.createElement('details')
    const title = document.createElement('summary')
    title.append(element('small', item.kind), element('strong', item.name), element('span', item.description))
    const source = element('a', 'View source ↗')
    source.href = `https://github.com/jaquevan/OpenCode-Setup/blob/main/${item.path}`
    card.append(title, element('pre', item.text), source)
    return card
  }))
}

query.addEventListener('input', render)
kind.addEventListener('change', render)
render()
