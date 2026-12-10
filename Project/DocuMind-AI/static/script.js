let pdfFiles = [];

// ================= UPLOAD =================
async function uploadFiles() {
    let files = document.getElementById("fileInput").files;
    let formData = new FormData();

    let list = document.getElementById("pdfList");
    let viewer = document.getElementById("pdfViewer");

    list.innerHTML = "";
    viewer.innerHTML = "";

    pdfFiles = [];

    let index = 0;

    for (let file of files) {
        formData.append("files", file);

        let url = URL.createObjectURL(file);
        pdfFiles.push({ url, type: file.type });

        list.innerHTML += `
            <button onclick="showFile(${index})">${file.name}</button>
        `;

        index++;
    }

    try {
    const response = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    if (!response.ok) {
        throw new Error("Upload failed");
    }

    showAllFiles();

} catch (error) {
    console.error("Upload Error:", error);
    alert("File upload failed. Check the terminal.");
}
}

// ================= CHAT =================
async function sendQuery() {
    let queryInput = document.getElementById("query");
    let query = queryInput.value.trim();

    if (!query) return;

    let chatBox = document.getElementById("chatBox");

    // USER MESSAGE
    chatBox.innerHTML += `<div class="user"><span>${query}</span></div>`;
    queryInput.value = "";

    // THINKING
    let thinkingId = "thinking-" + Date.now();
    chatBox.innerHTML += `<div class="ai" id="${thinkingId}"><span>⏳ Thinking...</span></div>`;
    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        let res = await fetch("/chat", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({query})
        });

        let data = await res.json();

        // REMOVE THINKING
        let thinkingDiv = document.getElementById(thinkingId);
        if (thinkingDiv) thinkingDiv.remove();

        // SHOW ANSWER
        chatBox.innerHTML += `
            <div class="ai">
                <span>${data.answer}</span>
            </div>
        `;

        chatBox.scrollTop = chatBox.scrollHeight;

        // 🔥 IMPORTANT: WAIT FOR PDF RENDER
        setTimeout(() => {
            highlightMatchedText(data.context);
        }, 2000);

    } catch (err) {
        console.error(err);
    }
}

// ================= SHOW ALL =================
/* async function showAllFiles() {
    let viewer = document.getElementById("pdfViewer");
    viewer.innerHTML = "";

    for (let file of pdfFiles) {
        if (file.type === "application/pdf") {
            await renderPDF(file.url);
        } else if (file.type.startsWith("image/")) {
            viewer.innerHTML += `
                <img src="${file.url}" style="width:100%; margin-bottom:10px;">
            `;
        }
    }
} */

/* async function showAllFiles() {
    const viewer = document.getElementById("pdfViewer");
    viewer.innerHTML = "";

    for (const file of pdfFiles) {

        if (
            file.type === "application/pdf"
        ) {
            try {
                await renderPDF(file.url);
            } catch (error) {
                console.error("PDF Error:", error);
                viewer.innerHTML +=
                    "<p>PDF could not be displayed.</p>";
            }

        } else if (
            file.type.startsWith("image/")
        ) {
            const img = document.createElement("img");

            img.src = file.url;
            img.alt = "Uploaded image";
            img.style.width = "100%";
            img.style.height = "auto";
            img.style.marginBottom = "15px";

            img.onerror = function() {
                viewer.innerHTML +=
                    "<p>Image loading failed: " +
                    file.name + "</p>";
            };

            viewer.appendChild(img);
        }
    }
} */

// ================= SHOW ALL FILES =================
async function showAllFiles() {
    const viewer = document.getElementById("pdfViewer");

    // Clear previous diagram or document display
    viewer.innerHTML = "";

    // Restore all uploaded files
    for (const file of pdfFiles) {
        if (file.type === "application/pdf") {
            await renderPDF(file.url);
        } 
        else if (file.type.startsWith("image/")) {
            const img = document.createElement("img");
            img.src = file.url;
            img.style.width = "100%";
            img.style.marginBottom = "10px";
            viewer.appendChild(img);
        }
    }
}

// ================= SHOW SINGLE =================
function showFile(index) {
    let viewer = document.getElementById("pdfViewer");
    viewer.innerHTML = "";

    let file = pdfFiles[index];

    if (file.type === "application/pdf") {
        renderPDF(file.url);
    } else if (file.type.startsWith("image/")) {
        viewer.innerHTML = `
            <img src="${file.url}" style="width:100%; border:1px solid #ccc;">
        `;
    }
}

// ================= RENDER PDF =================
async function renderPDF(url) {
    const pdf = await pdfjsLib.getDocument(url).promise;

    for (let i = 1; i <= pdf.numPages; i++) {
        let page = await pdf.getPage(i);
        let viewport = page.getViewport({ scale: 1.5 });

        let canvas = document.createElement("canvas");
        let ctx = canvas.getContext("2d");

        canvas.height = viewport.height;
        canvas.width = viewport.width;

        let container = document.createElement("div");
        container.style.position = "relative";

        container.appendChild(canvas);

        // TEXT LAYER
        let textLayerDiv = document.createElement("div");
        textLayerDiv.className = "textLayer";

        textLayerDiv.style.position = "absolute";
        textLayerDiv.style.top = "0";
        textLayerDiv.style.left = "0";
        textLayerDiv.style.height = canvas.height + "px";
        textLayerDiv.style.width = canvas.width + "px";

        container.appendChild(textLayerDiv);
        document.getElementById("pdfViewer").appendChild(container);

        await page.render({
            canvasContext: ctx,
            viewport: viewport
        }).promise;

        let textContent = await page.getTextContent();

        pdfjsLib.renderTextLayer({
            textContent: textContent,
            container: textLayerDiv,
            viewport: viewport,
            textDivs: []
        });
    }
}

// ================= HIGHLIGHT =================
/* function highlightMatchedText(context) {

    // REMOVE OLD
    document.querySelectorAll(".highlight-text").forEach(el => {
        el.classList.remove("highlight-text");
    });

    if (!context) return;

    let words = context
        .toLowerCase()
        .replace(/[^\w\s]/g, "")
        .split(/\s+/)
        .filter(word => word.length > 4);

    words = [...new Set(words)].slice(0, 10);

    let spans = document.querySelectorAll(".textLayer span");

    let count = 0;
    let MAX = 40;

    spans.forEach(span => {
        let text = span.textContent.toLowerCase().trim();

        if (
            words.some(word => text.includes(word)) &&
            count < MAX
        ) {
            span.classList.add("highlight-text");
            count++;
        }
    });
} */

/* function highlightMatchedText(context) {

    // REMOVE OLD
    document.querySelectorAll(".highlight-text").forEach(el => {
        el.classList.remove("highlight-text");
    });

    if (!context) return;

    // 🔥 STEP 1: CLEAN TEXT
    let cleanText = context
        .toLowerCase()
        .replace(/[^\w\s]/g, "");

    // 🔥 STEP 2: CREATE PHRASES (NOT WORDS)
    let words = cleanText.split(/\s+/).filter(w => w.length > 4);

    let phrases = [];

    // create 2-3 word phrases
    for (let i = 0; i < words.length - 2; i++) {
        let phrase = words[i] + " " + words[i+1];
        phrases.push(phrase);
    }

    // LIMIT phrases (VERY IMPORTANT)
    phrases = phrases.slice(0, 6);

    let spans = document.querySelectorAll(".textLayer span");

    let count = 0;
    let MAX = 20;

    spans.forEach((span, i) => {
        let current = span.textContent.toLowerCase().trim();
        let next = spans[i+1]?.textContent.toLowerCase().trim() || "";

        let combined = current + " " + next;

        if (
            phrases.some(p => combined.includes(p)) &&
            count < MAX
        ) {
            span.classList.add("highlight-text");
            count++;
        }
    });
} */

function highlightMatchedText(context) {

    // REMOVE OLD
    document.querySelectorAll(".highlight-text").forEach(el => {
        el.classList.remove("highlight-text");
    });

    if (!context) return;

    // CLEAN CONTEXT
    let cleanContext = context
        .toLowerCase()
        .replace(/[^\w\s]/g, "");

    let spans = document.querySelectorAll(".textLayer span");

    let count = 0;
    let MAX = 25;

    spans.forEach(span => {
        let text = span.textContent.toLowerCase().trim();

        // 🔥 MAIN LOGIC (BEST BALANCE)
        if (
            text.length > 4 &&
            cleanContext.includes(text) &&
            count < MAX
        ) {
            span.classList.add("highlight-text");
            count++;
        }
    });
}

/* async function getMindMap() {
    const res = await fetch("/mindmap");
    const data = await res.json();

    if (data.error) {
        alert(data.error);
        return;
    }

    document.getElementById("mindmap").innerHTML =
        "<pre>" + JSON.stringify(data, null, 2) + "</pre>";
}


async function getFlowchart() {
    const res = await fetch("/flowchart");
    const data = await res.json();

    if (data.error) {
        alert(data.error);
        return;
    }

    document.getElementById("flowchart").src = data.image + "?t=" + new Date().getTime();
} */

/* async function getMindMap() {
    const res = await fetch("/mindmap");
    const data = await res.json();

    if (data.error) {
        alert(data.error);
        return;
    }

    document.getElementById("mindmap_img").src =
        data.image + "?t=" + new Date().getTime();
}


async function getFlowchart() {
    const res = await fetch("/flowchart");
    const data = await res.json();

    if (data.error) {
        alert(data.error);
        return;
    }

    document.getElementById("flowchart_img").src =
        data.image + "?t=" + new Date().getTime();
} */

// ================= MIND MAP =================
async function getMindMap() {
    const viewer = document.getElementById("pdfViewer");

    viewer.innerHTML = "<p>Generating Mind Map...</p>";

    try {
        const res = await fetch("/mindmap");
        const data = await res.json();

        if (data.error) {
            viewer.innerHTML = "";
            alert(data.error);
            return;
        }

        viewer.innerHTML = "";

        const img = document.createElement("img");
        img.src = data.image + "?t=" + Date.now();
        img.style.width = "100%";

        viewer.appendChild(img);

    } catch (error) {
        viewer.innerHTML = "<p>Mind Map generation failed.</p>";
        console.error(error);
    }
}


// ================= FLOWCHART =================
async function getFlowchart() {
    const viewer = document.getElementById("pdfViewer");

    viewer.innerHTML = "<p>Generating Flowchart...</p>";

    try {
        const res = await fetch("/flowchart");
        const data = await res.json();

        if (data.error) {
            viewer.innerHTML = "";
            alert(data.error);
            return;
        }

        viewer.innerHTML = "";

        const img = document.createElement("img");
        img.src = data.image + "?t=" + Date.now();
        img.style.width = "100%";

        viewer.appendChild(img);

    } catch (error) {
        viewer.innerHTML = "<p>Flowchart generation failed.</p>";
        console.error(error);
    }
}