(async () => {
  await document.fonts.ready
  const root = document.documentElement
  const findings = []
  const rails = new Map()
  const width = root.clientWidth
  if (root.scrollWidth > width + 1)
    findings.push({ issue: 'page overflow', pixels: root.scrollWidth - width })
  for (const [index, node] of Array.from(document.querySelectorAll('body *')).entries()) {
    const rect = node.getBoundingClientRect()
    const style = getComputedStyle(node)
    if (!rect.width || !rect.height || style.visibility !== 'visible') continue
    if (rect.width <= 1 && rect.height <= 1 && style.clipPath === "inset(50%)") continue
    const flag = (issue) =>
      findings.push({
        issue,
        index,
        tag: node.localName,
        box: [rect.x, rect.y, rect.width, rect.height].map((n) => Math.round(n * 10) / 10),
      })
    const control = node.matches(
      'a[href],button,input:not([type=hidden]),textarea,select,summary,[role=button]',
    )
    if (control && (rect.width < 44 || rect.height < 44)) flag('small target')
    if (control && (rect.left < -1 || rect.right > width + 1)) flag('control outside viewport')
    if (
      node instanceof HTMLElement &&
      !node.matches('textarea,input,select') &&
      Array.from(node.childNodes).some((child) => child.nodeType === 3 && child.textContent.trim())
    ) {
      const clips = (value) => ['hidden', 'clip'].includes(value)
      if (
        (clips(style.overflowX) && node.scrollWidth > node.clientWidth + 1) ||
        (clips(style.overflowY) && node.scrollHeight > node.clientHeight + 1)
      )
        flag('clipped text')
    }
    if (node.matches('img') && node.complete && !node.naturalWidth) flag('broken image')
    const rail = node.getAttribute('data-rail')
    if (rail) {
      if (!rails.has(rail)) rails.set(rail, rect.left)
      if (Math.abs(rect.left - rails.get(rail)) > 0.5) flag('misaligned rail')
    }
  }
  return { width, height: root.clientHeight, scale: devicePixelRatio, findings }
})()
