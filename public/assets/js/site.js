(() => {
  const toggle = document.querySelector("[data-nav-toggle]");
  const panels = document.querySelector("[data-nav-panels]");
  if (toggle && panels) {
    toggle.addEventListener("click", () => {
      const open = panels.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  const canHover = window.matchMedia("(hover: hover) and (pointer: fine)").matches;

  document.querySelectorAll(".nav-dropdown").forEach((dropdown) => {
    const trigger = dropdown.querySelector(".nav-dropdown-trigger");
    if (!trigger) return;

    trigger.addEventListener("click", (event) => {
      if (canHover) return;
      event.preventDefault();
      const willOpen = !dropdown.classList.contains("is-open");
      document.querySelectorAll(".nav-dropdown.is-open").forEach((item) => {
        if (item !== dropdown) {
          item.classList.remove("is-open");
          const other = item.querySelector(".nav-dropdown-trigger");
          if (other) other.setAttribute("aria-expanded", "false");
        }
      });
      dropdown.classList.toggle("is-open", willOpen);
      trigger.setAttribute("aria-expanded", willOpen ? "true" : "false");
    });

    if (canHover) {
      dropdown.addEventListener("mouseenter", () => {
        trigger.setAttribute("aria-expanded", "true");
      });
      dropdown.addEventListener("mouseleave", () => {
        trigger.setAttribute("aria-expanded", "false");
        dropdown.classList.remove("is-open");
      });
    }
  });

  document.addEventListener("click", (event) => {
    document.querySelectorAll(".nav-dropdown.is-open").forEach((dropdown) => {
      if (!dropdown.contains(event.target)) {
        dropdown.classList.remove("is-open");
        const trigger = dropdown.querySelector(".nav-dropdown-trigger");
        if (trigger) trigger.setAttribute("aria-expanded", "false");
      }
    });
  });
})();
