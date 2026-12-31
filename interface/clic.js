// Un clic sur un élément marqué data-geste prévient Python.
element.addEventListener("click", (e) => {
  const cible = e.target.closest("[data-geste]");
  if (cible) trigger("geste", { nom: cible.dataset.geste, valeur: cible.dataset.valeur });
});
