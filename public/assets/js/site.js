(() => {
  const toggle = document.querySelector("[data-nav-toggle]");
  const panels = document.querySelector("[data-nav-panels]");
  if (toggle && panels) {
    toggle.addEventListener("click", () => {
      const open = panels.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  const toolForm = document.querySelector("form.tool-form");
  if (toolForm) {
    const fileInput = toolForm.querySelector("#file-input");
    const statusEl = toolForm.querySelector("#upload-status");
    const maxMb = Number(toolForm.dataset.maxUploadMb || 50);
    const maxBytes = maxMb * 1024 * 1024;

    const setUploadStatus = (message, isError = false) => {
      if (!statusEl) return;
      statusEl.textContent = message;
      statusEl.classList.toggle("is-error", isError);
      statusEl.classList.toggle("is-success", !isError && Boolean(message));
    };

    const oversizedFiles = (files) =>
      Array.from(files || []).filter((file) => file.size > maxBytes);

    const validateSelectedFiles = () => {
      if (!fileInput || !fileInput.files || fileInput.files.length === 0) {
        setUploadStatus("");
        return true;
      }
      const tooBig = oversizedFiles(fileInput.files);
      if (tooBig.length) {
        const names = tooBig.map((file) => file.name).join(", ");
        const verb = tooBig.length === 1 ? "is" : "are";
        setUploadStatus(
          `${names} ${verb} larger than the ${maxMb} MB limit. Choose a smaller file.`,
          true,
        );
        return false;
      }
      const label =
        fileInput.files.length === 1
          ? `${fileInput.files[0].name} ready.`
          : `${fileInput.files.length} files ready.`;
      setUploadStatus(label, false);
      return true;
    };

    if (fileInput) {
      fileInput.addEventListener("change", validateSelectedFiles);
    }

    toolForm.addEventListener("submit", (event) => {
      if (!validateSelectedFiles()) {
        event.preventDefault();
      }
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
