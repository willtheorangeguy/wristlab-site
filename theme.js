(() => {
  const key = 'wristlab.theme'
  const device = matchMedia('(prefers-color-scheme: dark)')
  const root = document.documentElement
  let preference = 'system'
  function read() {
    try { preference = localStorage.getItem(key) || 'system' } catch {}
    apply()
  }
  function apply() {
    const dark = preference === 'dark' || (preference === 'system' && device.matches)
    root.dataset.theme = root.dataset.bsTheme = dark ? 'dark' : 'light'
    for (const style of document.querySelectorAll('#hljs-light, #hljs-dark')) {
      style.disabled = style.id !== 'hljs-' + root.dataset.theme
    }
    for (const option of document.querySelectorAll('[data-mode]')) {
      option.setAttribute('aria-pressed', option.dataset.mode === preference)
    }
  }
  read()
  device.addEventListener('change', apply)
  addEventListener('pageshow', read)
  addEventListener('storage', event => { if (!event.key || event.key === key) read() })
  document.addEventListener('DOMContentLoaded', () => {
    const host = document.querySelector('header nav, .navbar > .container')
    if (!host) return
    const picker = document.createElement('details')
    picker.className = 'theme-picker'
    picker.innerHTML = `<summary aria-label="Choose color theme" title="Choose color theme">
      <svg aria-hidden="true" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">
      <path class="moon" d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10Z"/>
      <g class="sun"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/></g></svg>
      </summary><div role="group" aria-label="Color theme">
      <button data-mode="system">Use device setting</button>
      <button data-mode="light">Light</button>
      <button data-mode="dark">Dark</button></div>`
    host.insertBefore(picker, host.querySelector('.navbar-toggler'))
    const close = () => { picker.open = false; picker.querySelector('summary').focus() }
    picker.addEventListener('keydown', e => { if (e.key === 'Escape') close() })
    document.addEventListener('click', e => {
      if (!picker.contains(e.target)) picker.open = false
      if (!e.target.dataset.mode) return
      preference = e.target.dataset.mode
      try { localStorage.setItem(key, preference) } catch {}
      apply()
      close()
    })
    apply()
  })
})()
