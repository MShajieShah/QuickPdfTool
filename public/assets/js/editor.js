import * as pdfjsLib from "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/4.10.38/pdf.min.mjs";

pdfjsLib.GlobalWorkerOptions.workerSrc = "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/4.10.38/pdf.worker.min.mjs";

const fileInput = document.querySelector("#editor-file");
const pageInput = document.querySelector("#editor-page");
const pageTotal = document.querySelector("#page-total");
const canvas = document.querySelector("#editor-canvas");
const pageWrap = document.querySelector("#editor-page-wrap");
const textLayer = document.querySelector("#editor-text-layer");
const statusMessage = document.querySelector("#editor-status");
const operationList = document.querySelector("#operation-list");
const operationsInput = document.querySelector("#editor-operations");
const exportButton = document.querySelector("#editor-export");
const form = document.querySelector("#editor-form");
const prevPageButton = document.querySelector("#prev-page");
const nextPageButton = document.querySelector("#next-page");
const addTextModeButton = document.querySelector("#add-text-mode");
const boldToggleButton = document.querySelector("#bold-toggle");

let pdfFile = null;
let pdfDocument = null;
let operations = [];
let addTextMode = false;
let boldMode = false;
let renderScale = 1.45;

function setStatus(message, state = "") {
  statusMessage.textContent = message;
  statusMessage.classList.toggle("is-error", state === "error");
  statusMessage.classList.toggle("is-success", state === "success");
}

async function renderPage(pageNumber = 1) {
  if (!pdfDocument) {
    return;
  }
  const page = await pdfDocument.getPage(pageNumber);
  const viewport = page.getViewport({ scale: renderScale });
  const context = canvas.getContext("2d");
  canvas.width = viewport.width;
  canvas.height = viewport.height;
  pageWrap.style.width = `${viewport.width}px`;
  pageWrap.style.height = `${viewport.height}px`;
  textLayer.style.width = `${viewport.width}px`;
  textLayer.style.height = `${viewport.height}px`;
  textLayer.innerHTML = "";
  await page.render({ canvasContext: context, viewport }).promise;
  updatePageControls();
  await renderEditableTextLayer(page, viewport, pageNumber);
}

function currentPage() {
  const page = Number(pageInput.value || 1);
  return Math.max(1, page);
}

function syncOperations() {
  operationsInput.value = JSON.stringify(operations);
  operationList.innerHTML = "";
  operations.forEach((operation, index) => {
    const item = document.createElement("li");
    item.textContent = `${index + 1}. ${operation.type.replaceAll("_", " ")} on page ${operation.page}`;
    operationList.append(item);
  });
}

function multiplyTransforms(first, second) {
  return [
    first[0] * second[0] + first[2] * second[1],
    first[1] * second[0] + first[3] * second[1],
    first[0] * second[2] + first[2] * second[3],
    first[1] * second[2] + first[3] * second[3],
    first[0] * second[4] + first[2] * second[5] + first[4],
    first[1] * second[4] + first[3] * second[5] + first[5],
  ];
}

async function renderEditableTextLayer(page, viewport, pageNumber) {
  const textContent = await page.getTextContent();
  textContent.items.forEach((item) => {
    const text = item.str.trim();
    if (!text) {
      return;
    }

    const transform = multiplyTransforms(viewport.transform, item.transform);
    const fontHeight = Math.max(10, Math.hypot(transform[2], transform[3]));
    const left = transform[4];
    const top = transform[5] - fontHeight;
    const width = Math.max(24, item.width * renderScale);

    const box = document.createElement("div");
    box.className = "editable-pdf-text";
    box.contentEditable = "true";
    box.spellcheck = false;
    box.textContent = text;
    box.dataset.original = text;
    box.dataset.fontSize = String(fontHeight / renderScale);
    box.dataset.x = String(left / renderScale);
    box.dataset.y = String(top / renderScale);
    box.dataset.bold = isBoldTextItem(item, textContent) ? "true" : "false";
    box.classList.toggle("is-bold", box.dataset.bold === "true");
    box.style.left = `${left}px`;
    box.style.top = `${top}px`;
    box.style.width = `${width}px`;
    box.style.fontSize = `${fontHeight}px`;
    box.style.lineHeight = `${fontHeight * 1.15}px`;

    box.addEventListener("focus", () => {
      box.classList.add("is-editing");
    });
    box.addEventListener("blur", () => {
      box.classList.remove("is-editing");
      queueTextReplacement(box, pageNumber);
    });
    box.addEventListener("keydown", (event) => {
      if (event.key === "Enter") {
        event.preventDefault();
        box.blur();
      }
    });

    textLayer.append(box);
  });
}

function isBoldTextItem(item, textContent) {
  const style = textContent.styles?.[item.fontName] || {};
  const fontName = `${item.fontName || ""} ${style.fontFamily || ""}`.toLowerCase();
  return fontName.includes("bold") || fontName.includes("black") || fontName.includes("heavy");
}

function queueTextReplacement(box, pageNumber) {
  const original = box.dataset.original || "";
  const replacement = box.textContent.trim();
  if (!original || replacement === original) {
    return;
  }

  operations = operations.filter((operation) => {
    return !(operation.type === "replace_text" && operation.page === pageNumber && operation.search === original);
  });
  operations.push({
    type: "replace_text",
    page: pageNumber,
    search: original,
    replacement,
    size: Number(box.dataset.fontSize || 12),
    x: Number(box.dataset.x || 0),
    y: Number(box.dataset.y || 0),
    bold: boldMode || box.dataset.bold === "true",
  });
  box.dataset.original = replacement;
  syncOperations();
  setStatus("Text edit saved in queue. Export to download edited PDF.", "success");
}

function updatePageControls() {
  const total = pdfDocument ? pdfDocument.numPages : 0;
  pageTotal.textContent = `/ ${total}`;
  pageInput.max = String(total || 1);
  prevPageButton.disabled = !pdfDocument || currentPage() <= 1;
  nextPageButton.disabled = !pdfDocument || currentPage() >= total;
}

const maxFileBytes = 50 * 1024 * 1024;

fileInput.addEventListener("change", async () => {
  pdfFile = fileInput.files[0];
  operations = [];
  syncOperations();
  exportButton.disabled = !pdfFile;
  if (!pdfFile) {
    setStatus("Upload a PDF to start editing.");
    return;
  }
  if (pdfFile.size > maxFileBytes) {
    const name = pdfFile.name;
    pdfFile = null;
    fileInput.value = "";
    exportButton.disabled = true;
    setStatus(`${name} is larger than the 50 MB limit.`, "error");
    return;
  }

  const bytes = await pdfFile.arrayBuffer();
  pdfDocument = await pdfjsLib.getDocument({ data: bytes }).promise;
  pageInput.max = pdfDocument.numPages;
  pageInput.value = "1";
  await renderPage(1);
  setStatus(`${pdfDocument.numPages} page PDF loaded. Click text on the page to edit it directly.`, "success");
});

pageInput.addEventListener("change", () => {
  renderPage(currentPage()).catch((error) => setStatus(error.message, "error"));
});

prevPageButton.addEventListener("click", () => {
  if (currentPage() > 1) {
    pageInput.value = String(currentPage() - 1);
    renderPage(currentPage()).catch((error) => setStatus(error.message, "error"));
  }
});

nextPageButton.addEventListener("click", () => {
  if (pdfDocument && currentPage() < pdfDocument.numPages) {
    pageInput.value = String(currentPage() + 1);
    renderPage(currentPage()).catch((error) => setStatus(error.message, "error"));
  }
});

document.querySelectorAll("[data-op]").forEach((button) => {
  button.addEventListener("click", () => {
    const type = button.dataset.op;
    const operation = { type, page: currentPage() };

    if (type === "rotate_page") {
      operation.degrees = 90;
    }
    operations.push(operation);
    syncOperations();
    setStatus("Page edit queued. Export to apply changes.", "success");
  });
});

addTextModeButton.addEventListener("click", () => {
  addTextMode = !addTextMode;
  addTextModeButton.classList.toggle("is-active", addTextMode);
  setStatus(addTextMode ? "Click anywhere on the page to place new text." : "Add text mode off.");
});

boldToggleButton.addEventListener("click", () => {
  boldMode = !boldMode;
  boldToggleButton.classList.toggle("is-active", boldMode);
  setStatus(boldMode ? "Bold mode on. Edited or added text will export bold." : "Bold mode off.");
});

pageWrap.addEventListener("click", (event) => {
  if (!addTextMode || !pdfDocument || event.target.classList.contains("editable-pdf-text")) {
    return;
  }

  const rect = pageWrap.getBoundingClientRect();
  const x = event.clientX - rect.left;
  const y = event.clientY - rect.top;
  const box = document.createElement("div");
  box.className = "editable-pdf-text is-editing is-new";
  box.contentEditable = "true";
  box.spellcheck = false;
  box.textContent = "New text";
  box.style.left = `${x}px`;
  box.style.top = `${y}px`;
  box.style.minWidth = "120px";
  box.style.fontSize = "18px";
  box.style.lineHeight = "22px";
  box.classList.toggle("is-bold", boldMode);
  textLayer.append(box);
  box.focus();

  const saveNewText = () => {
    const text = box.textContent.trim();
    if (!text) {
      box.remove();
      return;
    }
    operations.push({
      type: "add_text",
      page: currentPage(),
      text,
      x: Math.round(x / renderScale),
      y: Math.round(y / renderScale),
      size: 14,
      bold: boldMode,
    });
    syncOperations();
    setStatus("New text queued. Export to apply changes.", "success");
  };
  box.addEventListener("blur", saveNewText, { once: true });
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (!pdfFile) {
    setStatus("Upload a PDF first.", "error");
    return;
  }

  exportButton.disabled = true;
  setStatus("Applying edits...");
  const data = new FormData();
  data.append("files", pdfFile, pdfFile.name);
  data.append("operations", JSON.stringify(operations));

  try {
    const response = await fetch("/edit-pdf", { method: "POST", body: data });
    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: "Editor export failed." }));
      throw new Error(error.detail || "Editor export failed.");
    }
    const blob = await response.blob();
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    link.href = url;
    link.download = "edited.pdf";
    document.body.append(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
    setStatus("Edited PDF downloaded.", "success");
  } catch (error) {
    setStatus(error.message, "error");
  } finally {
    exportButton.disabled = false;
  }
});
