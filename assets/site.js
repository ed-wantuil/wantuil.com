// Realce opcional: todo o conteúdo do site funciona sem este arquivo.
document.documentElement.classList.add("js");
(function () {
  var lista = document.querySelector(".hero-lista");
  if (!lista) return;
  var itens = lista.querySelectorAll(".tarefas li"), cont = lista.querySelector(".lista-cont");
  function atualiza() {
    var feitas = lista.querySelectorAll(".tarefas li:not(.pendente)").length;
    if (cont) cont.textContent = feitas + "/" + itens.length;
    lista.classList.toggle("incompleta", feitas < itens.length);
  }
  itens.forEach(function (li) {
    li.addEventListener("click", function (ev) {
      if (ev.target.closest("a")) return;       // o link do produto continua sendo link
      li.classList.toggle("pendente");
      atualiza();
    });
  });
})();
// fecha o menu do celular ao escolher um item
document.querySelectorAll(".menu a").forEach(function (a) {
  a.addEventListener("click", function () { a.closest("details").removeAttribute("open"); });
});
