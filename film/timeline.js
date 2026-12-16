// Shots use one clock in seconds. Each iframe runs the bundled study in isolation.
const $ = (s) => document.querySelector(s)
const frames = Object.fromEntries([...document.querySelectorAll('iframe')].map((f) => [f.dataset.study, f]))
const scene = (name, selector) => frames[name].contentDocument.querySelector(selector)
const clamp = (x) => Math.max(0, Math.min(1, x))
const progress = (t, start, duration) => clamp((t - start) / duration)
const out = (t, start, duration) => 1 - (1 - progress(t, start, duration)) ** 4
const ease = (t, start, duration) => (1 - Math.cos(Math.PI * progress(t, start, duration))) / 2
const put = (node, x = 0, y = 0, s = 1, r = 0) => {
  node.style.transform = 'translate(' + x + 'px,' + y + 'px) rotate(' + r + 'deg) scale(' + s + ')'
}
function reveal(node, t, delay, y = 82) {
  const x = out(t, delay, 0.72)
  put(node, 0, y * (1 - x))
  node.style.opacity = clamp(x * 1.6)
}
async function prepare(studies) {
  await Promise.all(
    Object.entries(frames).map(
      ([name, frame]) =>
        new Promise((resolve) => {
          frame.onload = async () => {
            const doc = frame.contentDocument
            const style = doc.createElement('style')
            style.textContent =
              '*{transition:none!important;animation:none!important;caret-color:transparent!important} ::-webkit-scrollbar{display:none}'
            doc.head.append(style)
            await doc.fonts.ready
            resolve()
          }
          frame.srcdoc = studies[frame.dataset.source || name]
        }),
    ),
  )
  const poster = scene('post', 'body > svg').cloneNode(true)
  poster.setAttribute(
    'style',
    'fill:#191439;--ink:#191439;--paper:#ff754c;--light:#ffe4eb;font-weight:700;letter-spacing:-.04em',
  )
  poster
    .querySelectorAll('.title')
    .forEach((el) => el.setAttribute('style', 'font-size:202px;font-weight:950;letter-spacing:-11px'))
  $('#stack2').append(poster)
  const bloom = scene('print', 'svg').cloneNode(true)
  $('#stack3').append(bloom)
  const mark = bloom.cloneNode(true)
  mark.setAttribute('viewBox', '0 0 360 340')
  mark.querySelector('text').remove()
  mark.querySelector('#pair').id = 'markPair'
  mark.querySelectorAll('use').forEach((n) => n.setAttribute('href', '#markPair'))
  mark.querySelector('title').remove()
  $('#flower').append(mark)
  const paths = []
  for (let i = 0; i < 33; i++) {
    const points = []
    for (let j = 0; j <= 240; j++) {
      const a = (j / 240) * Math.PI * 2
      const radius = (210 + i * 31) * (1 + 0.09 * Math.sin(3 * a + i * 0.027) + 0.06 * Math.cos(5 * a))
      points.push([1500 + radius * Math.cos(a), 780 + 0.85 * radius * Math.sin(a)].join(' '))
    }
    paths.push(
      '<path fill="none" stroke="#75a398" opacity=".29" stroke-width="2" d="M' + points.join('L') + 'Z"/>',
    )
  }
  $('#contours').innerHTML = paths.join('')
  await document.fonts.ready
}
function cursor(t, name, selector, hit, dx = 210, dy = 180, stay = 0.68) {
  if (t < hit - 0.72 || t > hit + stay) return
  const iframe = frames[name],
    rect = iframe.getBoundingClientRect()
  const target = scene(name, selector).getBoundingClientRect()
  const k = rect.width / iframe.offsetWidth
  const x = rect.x + (target.x + target.width * 0.72) * k,
    y = rect.y + (target.y + target.height * 0.55) * k
  const path = 1 - ease(t, hit - 0.72, 0.67),
    fade = 1 - ease(t, hit + stay - 0.26, 0.26)
  $('#pointer').style.opacity = fade * ease(t, hit - 0.72, 0.16)
  put(
    $('#pointer'),
    x - 4 + dx * path,
    y - 4 + dy * path + 30 * Math.sin(path * 3.14),
    1 - 0.2 * Math.exp(-((t - hit) ** 2) / 0.006),
  )
  const wave = out(t, hit, 0.46)
  $('#ripple').style.opacity = t >= hit ? 1 - wave : 0
  put($('#ripple'), x - 60, y - 60, 0.2 + wave)
}
const shots = [
  [0, 'intro'],
  [3, 'brief'],
  [6, 'hike'],
  [10, 'graph'],
  [13, 'notes'],
  [18, 'air'],
  [22, 'press'],
  [26, 'brief'],
  [28.5, 'product'],
  [38, 'triptych'],
  [41, 'retreat'],
  [48, 'flavors'],
  [55, 'proof'],
  [58.5, 'vinyl'],
  [62, 'finish'],
]
function draw(time) {
  const [start, id] = shots.findLast(([at]) => time >= at)
  const t = time - start + (start === 0 ? 0.12 : 0)
  for (const node of document.querySelectorAll('section'))
    node.style.display = node.id === id ? 'block' : 'none'
  $('#pointer').style.opacity = $('#ripple').style.opacity = 0
  const root = $('#' + id)
  const lines = [...root.querySelectorAll('h2>span:not(.dot),h1>span,.sub')]
  lines.forEach((node, i) => reveal(node, t, i * 0.12))
  if (id === 'intro') {
    for (let i = 0; i < 3; i++) {
      const a = out(t, 0.02 + i * 0.14, 0.83)
      const z = ease(t, 2.52, 0.5)
      put(
        $('#stack' + (i + 1)),
        [0, 16, 6][i] * Math.sin(t * 1.5),
        780 * (1 - a) - z * 1300 + i * 4 * Math.sin(t * 2),
        0.9 + 0.1 * a,
        [-16, 15, 1][i] + 22 * (1 - a) + 14 * z + Math.sin(t * 1.8 + i) * 2,
      )
    }
    put($('#intro .left'), -1000 * ease(t, 2.61, 0.44))
  }
  if (id === 'brief') {
    reveal($('.code'), t, 0, 45)
    const value = start === 26 ? 'Design a camera landing page.' : 'Design a hiking app.'
    $('#prompt').style.fontSize = start === 26 ? '110px' : ''
    $('#prompt').textContent = value.slice(0, Math.floor(progress(t, 0.24, 1.48) * value.length))
    put($('#brief .left'), 0, 0, 0.98 + t * 0.012)
  }
  if (id === 'hike') {
    put($('#contours'), -t * 15, t * 8, 1 + t * 0.018, -t * 1.2)
    const a = out(t, 0, 0.83)
    put($('#mobile'), 320 * (1 - a), 120 * (1 - a) - t * 3, 0.91 + a * 0.08 + t * 0.008, 9 * (1 - a))
    const button = scene('app', 'button')
    if ((button.getAttribute('aria-pressed') === 'true') !== t >= 2.5) button.click()
    scene('app', 'figure').style.clipPath = 'inset(0 ' + 100 * (1 - ease(t, 0.54, 1.28)) + '% 0 0)'
    cursor(t, 'app', 'button', 2.5, 160, -170)
  }
  if (id === 'graph') {
    const line = scene('chart', '#profile')
    line.style.clipPath = 'inset(0 ' + 100 * (1 - ease(t, 0, 1.55)) + '% 0 0)'
    const svg = scene('chart', 'body > svg')
    for (const n of svg.querySelectorAll('circle,text[x="1016.57"],path[stroke-dasharray]'))
      n.style.opacity = ease(t, 0.9, 0.4)
    svg.style.transform = 'scale(' + (1 + 0.015 * t) + ')'
  }
  if (id === 'notes') {
    const fold = ease(t, 2.04, 0.84)
    const width = Math.round(810 - 420 * fold)
    $('#book').style.width = width * 1.3 + 'px'
    frames.duo.style.width = width + 'px'
    put($('#book'), (1 - out(t, 0, 0.7)) * 380 - fold * 193, 0)
    const note = scene('duo', '#note')
    const draft = 'Red petals in the tall grass.'
    if (t < 4.2 && note.ownerDocument.activeElement !== note) note.focus({ preventScroll: true })
    note.value = draft.slice(
      0,
      Math.floor(draft.length * (0.56 * progress(t, 0.54, 1.34) + 0.44 * progress(t, 2.94, 1.08))),
    )
    note.dispatchEvent(new Event('input', { bubbles: true }))
    if (t >= 4.22) scene('duo', '.action').click()
    cursor(t, 'duo', '.action', 4.22, -160, 80)
    lines[2].style.opacity = ease(t, 1.73, 0.42)
  }
  if (id === 'air') {
    const plane = scene('sky', '.plane'),
      a = out(t, 0, 1.08)
    put(
      plane,
      -740 * (1 - a),
      255 * (1 - a) + Math.sin(t * 2.7) * 6,
      0.8 + 0.2 * a,
      -27 * (1 - a) + Math.sin(t * 3) * 2,
    )
    reveal(scene('sky', 'h1'), t, 0.18)
    reveal(scene('sky', 'p'), t, 0.3)
    reveal(scene('sky', '.action'), t, 0.43)
    cursor(t, 'sky', '#open', 2.22, 180, 158, 0.18)
    const dialog = scene('sky', 'dialog')
    if (t >= 2.22) {
      if (!dialog.open) scene('sky', '#open').click()
      put(dialog, 0, 24 * (1 - out(t, 2.22, 0.3)), 0.89 + 0.11 * out(t, 2.22, 0.35))
      const textarea = scene('sky', '#letter')
      textarea.value = 'I saved you a seat.'.slice(0, Math.floor(progress(t, 2.45, 1.05) * 19))
      textarea.dispatchEvent(new Event('input'))
    } else if (dialog.open) dialog.close()
  }
  if (id === 'press') {
    const choice = Number(t >= 1.5) + Number(t >= 2.5)
    const svg = scene('print', 'svg')
    const index = () => ['', 'cool', 'rose'].indexOf(svg.getAttribute('class') || '')
    for (let n = 0; n < 3 && index() !== choice; n++) scene('print', 'button').click()
    const hit = [0, 1.5, 2.5][choice]
    const a = out(t, hit, 0.58)
    put(svg, 0, choice ? 0 : 260 * (1 - a), 1 - 0.09 * (1 - a), 7 + (choice === 1 ? -15 : 14) * (1 - a))
    cursor(t, 'print', 'button', 1.5, 210, 90, 0.32)
    cursor(t, 'print', 'button', 2.5, 110, 70)
  }
  if (id === 'product') {
    const camera = (selector) => scene('camera', selector)
    const enter = out(t, 0, 0.94)
    reveal(camera('.hero > div'), t, 0.09)
    put(camera('#camera'), 210 * (1 - enter), 0, 0.87 + enter * 0.13, -7 * (1 - enter))
    const finishes = [
      [0, '#ember'],
      [1.5, '#moss'],
      [2.5, '#chalk'],
      [3.5, '#ember'],
    ]
    const [, finish] = finishes.findLast(([at]) => t >= at)
    if (camera(finish).getAttribute('aria-pressed') !== 'true') camera(finish).click()
    for (const [at, selector] of finishes.slice(1)) cursor(t, 'camera', selector, at, 90, 60, 0.35)
    frames.camera.contentWindow.scrollTo(0, Math.round(camera('#lens').offsetTop * ease(t, 4, 1.12)))
    const stops = [
      [0, 2.8],
      [6.25, 5.6],
      [7.4, 11],
      [8.5, 2.8],
    ]
    const selector = (stop) => '[data-stop="' + stop + '"]'
    const index = stops.findLastIndex(([at]) => t >= at)
    const [hit, stop] = stops[index]
    const choice = camera(selector(stop))
    if (choice.getAttribute('aria-pressed') !== 'true') choice.click()
    const k = ease(t, hit, 0.38)
    const previous = stops[Math.max(0, index - 1)][1]
    camera('#iris').setAttribute('r', 63 * 2.8 * ((1 - k) / previous + k / stop))
    camera('#blades').setAttribute('transform', 'rotate(' + 17 * Math.max(0, index - 1 + k) + ')')
    for (const [at, f] of stops.slice(1)) cursor(t, 'camera', selector(f), at, 130, 85, 0.4)
  }
  if (id === 'triptych') {
    frames.lens.contentWindow.scrollTo(0, scene('lens', '#lens').offsetTop)
    frames.specs.contentWindow.scrollTo(0, scene('specs', '#specs').offsetTop)
    for (const [i, phone] of [...$('#phones').children].entries()) {
      const a = out(t, i * 0.14, 0.94)
      put(phone, 0, (1 - a) * 950 + (i === 1 ? -36 : 36) + 10 * Math.sin(t * 1.7 + i), 0.94 + 0.06 * a)
    }
  }
  if (id === 'retreat') {
    const cabin = (selector) => scene('pinefall', selector)
    const dusk = ease(t, 2, 1.05)
    const night = ease(t, 4.5, 1.15)
    const selected = cabin(t < 2 ? '#dawn' : t < 4.5 ? '#dusk' : '#night')
    if (selected.getAttribute('aria-pressed') !== 'true') selected.click()
    cabin('canvas:nth-child(2)').style.opacity = dusk
    cabin('canvas:nth-child(3)').style.opacity = night
    cabin('body').classList.toggle('night', night >= 0.5)
    put(cabin('#land'), 0, 0, 1.065 - 0.065 * ease(t, 0, 7))
    reveal(cabin('h1'), t, 0.08, 36)
    reveal(cabin('main p'), t, 0.27, 24)
    cursor(t, 'pinefall', '#dusk', 2, -174, -98)
    cursor(t, 'pinefall', '#night', 4.5, -133, 86)
  }
  if (id === 'flavors') {
    const soda = (selector) => scene('rind', selector)
    const hits = [0, 2, 4, 5.75]
    const i = hits.findLastIndex((hit) => t >= hit)
    const target = ['orange', 'lime', 'ruby'][i % 3]
    for (let j = 0; j < 3 && soda('body').dataset.flavor !== target; j++) soda('#next').click()
    const age = t - hits[i]
    const swing = 1 - out(age, 0, 0.64)
    const bob = 8 * Math.sin(t * Math.PI)
    put(
      soda('#product'),
      0,
      bob + (i ? -64 : 420) * swing,
      1 - 0.12 * swing,
      12 + 3 * Math.cos(t * 2.3) - swing * (i ? 24 : 38),
    )
    const decor = soda('#decor')
    decor.style.transformOrigin = '700px 340px'
    put(decor, 0, -bob, 1 + 0.12 * swing, swing * 11 + 2 * Math.sin(t * 2))
    reveal(soda('#back'), age, 0, 55)
    for (const hit of hits.slice(1)) cursor(t, 'rind', '#next', hit, -132, -76, 0.46)
  }
  if (id === 'proof') {
    put($('#jobs'), 420 * (1 - out(t, 0, 0.8)), 0)
    const first = scene('queue', '.job button')
    if ((first.textContent === 'Undo') !== (t >= 1.25 && t < 2.5)) first.click()
    cursor(t, 'queue', '.job button', 1.25, -220, 190, 0.52)
    cursor(t, 'queue', '.job button', 2.5, -120, 70)
    lines[1].style.opacity = ease(t, 0.66, 0.42)
    lines[2].style.opacity = ease(t, 1.52, 0.42)
  }
  if (id === 'vinyl') {
    const a = out(t, 0, 0.69)
    put($('#record'), -130 * (1 - a), 560 * (1 - a), 0.86 + 0.14 * a, -10 * (1 - a) - 2 + t * 1.3)
    const discs = frames.post.contentDocument.querySelectorAll('use[href="#disc"]')
    discs.forEach((d, i) =>
      d.setAttribute(
        'transform',
        (i ? 'translate(350 777)' : 'translate(719 594)') + ' rotate(' + (i ? -1 : 1) * t * 105 + ')',
      ),
    )
    const stars = frames.post.contentDocument.querySelectorAll('use[href="#star"]')
    stars.forEach((s, i) => (s.style.opacity = 0.6 + 0.4 * Math.sin(t * 6.28 + i)))
  }
  if (id === 'finish') {
    const a = out(t, 0, 0.72)
    put($('#flower'), 0, -200 * (1 - a), 0.4 + 0.6 * a, -145 * (1 - a) + t * 7)
    reveal($('#finish h2'), t, 0.08, 70)
    reveal($('#finish .code'), t, 0.34, 50)
  }
  const wipe = $('#wipe')
  wipe.style.display = 'none'
  for (const [at, color] of [
    [3, '#ffcf47'],
    [6, '#ffbc80'],
    [13, '#d2dfb6'],
    [18, '#8bcdff'],
    [22, '#ffcf47'],
    [26, '#ffcf47'],
    [28.5, '#ee5d2d'],
    [38, '#f9b851'],
    [41, '#93c4d2'],
    [48, '#ffa71e'],
    [55, '#3133bf'],
    [58.5, '#ff754c'],
    [62, '#f8f6e9'],
  ]) {
    if (Math.abs(time - at) < 0.31) {
      wipe.style.display = 'block'
      wipe.style.background = color
      const k = ease(time, at - 0.31, 0.62)
      wipe.style.clipPath = 'circle(' + 75 * Math.sin(k * Math.PI) + '% at ' + k * 100 + '% 50%)'
    }
  }
}
