// Nas páginas públicas (www), os botões que abrem o app precisam ir para o endereço da plataforma (plataforma.), que é outro.
// (app.provaxai.com.br é o app antigo, só de Legislação de Trânsito: não é este.)
// Em teste no computador (sem www) os links ficam como estão.
;(function () {
  if (location.hostname.indexOf('www.') !== 0) return
  var app = location.protocol + '//plataforma.' + location.hostname.slice(4)
  function ajustar(a) {
    var h = a.getAttribute('href') || ''
    if (h.indexOf('/#/') === 0) a.setAttribute('href', app + h)
    else if (h === '/vitrine/') a.setAttribute('href', '/')
  }
  document.querySelectorAll('a[href]').forEach(ajustar)
  // links criados depois que a página abriu
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href]')
    if (a) ajustar(a)
  }, true)
})()
