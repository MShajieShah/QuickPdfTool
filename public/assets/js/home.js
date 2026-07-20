(() => {
  const chips = document.querySelectorAll(".filter-chip");
  const sections = document.querySelectorAll(".tool-category");
  if (!chips.length || !sections.length) return;

  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      const filter = chip.dataset.filter;
      chips.forEach((item) => item.classList.toggle("is-active", item === chip));

      sections.forEach((section) => {
        const match = filter === "all" || section.dataset.category === filter;
        section.hidden = !match;
      });
    });
  });
})();
