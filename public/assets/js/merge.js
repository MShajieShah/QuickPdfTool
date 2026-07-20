const form = document.querySelector("#merge-form");
const fileInput = document.querySelector("#file-input");
const dropZone = document.querySelector("#drop-zone");
const fileList = document.querySelector("#file-list");
const fileCount = document.querySelector("#file-count");
const clearButton = document.querySelector("#clear-files");
const submitButton = document.querySelector("#submit-button");
const statusMessage = document.querySelector("#status-message");

let selectedFiles = [];
const maxFiles = 25;
const maxFileBytes = 50 * 1024 * 1024;

function humanSize(bytes) {
  if (bytes < 1024 * 1024) {
    return `${Math.round(bytes / 1024)} KB`;
  }
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function setStatus(message, state = "") {
  statusMessage.textContent = message;
  statusMessage.classList.toggle("is-error", state === "error");
  statusMessage.classList.toggle("is-success", state === "success");
}

function syncInputFiles() {
  const transfer = new DataTransfer();
  selectedFiles.forEach((file) => transfer.items.add(file));
  fileInput.files = transfer.files;
}

function renderFiles() {
  fileList.innerHTML = "";
  fileCount.textContent = selectedFiles.length
    ? `${selectedFiles.length} file${selectedFiles.length === 1 ? "" : "s"} selected.`
    : "No files selected.";
  submitButton.disabled = selectedFiles.length < 2;

  selectedFiles.forEach((file, index) => {
    const item = document.createElement("li");
    item.draggable = true;
    item.dataset.index = index;

    const meta = document.createElement("span");
    meta.className = "file-meta";
    const name = document.createElement("strong");
    name.textContent = `${index + 1}. ${file.name}`;
    const size = document.createElement("small");
    size.textContent = humanSize(file.size);
    meta.append(name, size);

    const actions = document.createElement("span");
    actions.className = "file-actions";
    [
      ["up", "Up", `Move ${file.name} up`],
      ["down", "Down", `Move ${file.name} down`],
      ["remove", "X", `Remove ${file.name}`],
    ].forEach(([action, label, ariaLabel]) => {
      const button = document.createElement("button");
      button.type = "button";
      button.dataset.action = action;
      button.setAttribute("aria-label", ariaLabel);
      button.textContent = label;
      actions.append(button);
    });

    item.append(meta, actions);
    fileList.append(item);
  });

  syncInputFiles();
}

function addFiles(files) {
  const incoming = Array.from(files).filter((file) => {
    const isPdf = file.type === "application/pdf" || file.name.toLowerCase().endsWith(".pdf");
    return isPdf && file.size <= maxFileBytes;
  });

  selectedFiles = [...selectedFiles, ...incoming].slice(0, maxFiles);
  setStatus(
    incoming.length ? "" : "Please choose PDF files only, up to 50 MB each.",
    incoming.length ? "" : "error",
  );
  renderFiles();
}

function moveFile(fromIndex, toIndex) {
  if (toIndex < 0 || toIndex >= selectedFiles.length) {
    return;
  }
  const [file] = selectedFiles.splice(fromIndex, 1);
  selectedFiles.splice(toIndex, 0, file);
  renderFiles();
}

fileInput.addEventListener("change", () => addFiles(fileInput.files));

clearButton.addEventListener("click", () => {
  selectedFiles = [];
  setStatus("");
  renderFiles();
});

dropZone.addEventListener("dragover", (event) => {
  event.preventDefault();
  dropZone.classList.add("is-dragging");
});

dropZone.addEventListener("dragleave", () => {
  dropZone.classList.remove("is-dragging");
});

dropZone.addEventListener("drop", (event) => {
  event.preventDefault();
  dropZone.classList.remove("is-dragging");
  addFiles(event.dataTransfer.files);
});

fileList.addEventListener("click", (event) => {
  const button = event.target.closest("button");
  const item = event.target.closest("li");
  if (!button || !item) {
    return;
  }

  const index = Number(item.dataset.index);
  if (button.dataset.action === "up") {
    moveFile(index, index - 1);
  }
  if (button.dataset.action === "down") {
    moveFile(index, index + 1);
  }
  if (button.dataset.action === "remove") {
    selectedFiles.splice(index, 1);
    renderFiles();
  }
});

let dragIndex = null;

fileList.addEventListener("dragstart", (event) => {
  const item = event.target.closest("li");
  dragIndex = item ? Number(item.dataset.index) : null;
});

fileList.addEventListener("dragover", (event) => {
  event.preventDefault();
});

fileList.addEventListener("drop", (event) => {
  event.preventDefault();
  const item = event.target.closest("li");
  if (dragIndex === null || !item) {
    return;
  }
  moveFile(dragIndex, Number(item.dataset.index));
  dragIndex = null;
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (selectedFiles.length < 2) {
    setStatus("Upload at least two PDF files to merge.", "error");
    return;
  }

  setStatus("Uploading and merging PDFs...");
  submitButton.disabled = true;

  const data = new FormData();
  selectedFiles.forEach((file) => data.append("files", file, file.name));

  try {
    const response = await fetch(form.action, {
      method: "POST",
      body: data,
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: "Merge failed. Please try again." }));
      throw new Error(error.detail || "Merge failed. Please try again.");
    }

    const blob = await response.blob();
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = "merged.pdf";
    document.body.append(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
    setStatus("Merged PDF downloaded.", "success");
  } catch (error) {
    setStatus(error.message, "error");
  } finally {
    submitButton.disabled = selectedFiles.length < 2;
  }
});

renderFiles();
