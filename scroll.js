const steps = [...document.querySelectorAll('section')]
function updateWatch() {
  const focus = innerHeight * (matchMedia('(max-width:750px)').matches ? .72 : .5)
  const current = Math.max(0, steps.findLastIndex(step => step.getBoundingClientRect().top <= focus))
  document.querySelectorAll('aside .face').forEach(face => {
    face.classList.toggle('active', Number(face.dataset.frame) === current)
  })
}
if (steps.length) {
  addEventListener('scroll', updateWatch, {passive:true})
  addEventListener('resize', updateWatch)
  updateWatch()
}
