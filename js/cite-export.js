(() => {
    // Copy-BibTeX: copies the work's embedded BibTeX entry to the clipboard.
    // Wired by build_work_pages.py (button id=cite-bibtex-btn; data in
    // script#work-bibtex). CSP-safe: external file, no inline handlers.
    "use strict";

    const FALLBACK_MS = 2000;

    function readBibtex() {
        const node = document.getElementById("work-bibtex");
        if (!node) return "";
        try {
            const entry = JSON.parse(node.textContent || "");
            return typeof entry === "string" ? entry : "";
        } catch (err) {
            return "";
        }
    }

    function flash(button) {
        const original = button.dataset.originalLabel || button.textContent;
        button.dataset.originalLabel = original;
        button.textContent = "Copied";
        button.disabled = true;
        setTimeout(() => {
            button.textContent = original;
            button.disabled = false;
        }, FALLBACK_MS);
    }

    function legacyCopy(text) {
        const scratch = document.createElement("textarea");
        scratch.value = text;
        scratch.setAttribute("readonly", "");
        scratch.style.position = "fixed";
        scratch.style.left = "-9999px";
        document.body.appendChild(scratch);
        scratch.select();
        let ok = false;
        try {
            ok = document.execCommand("copy");
        } catch (err) {
            ok = false;
        }
        document.body.removeChild(scratch);
        return ok;
    }

    function copyText(text) {
        if (navigator.clipboard && window.isSecureContext) {
            return navigator.clipboard.writeText(text).then(() => true, () => legacyCopy(text));
        }
        return Promise.resolve(legacyCopy(text));
    }

    function element(tag, text) {
        const node = document.createElement(tag);
        node.textContent = text;
        return node;
    }

    function copyButton(label, text) {
        const button = element("button", label);
        button.type = "button";
        button.className = "btn btn-outline";
        button.setAttribute("aria-live", "polite");
        button.addEventListener("click", async () => {
            const copied = await copyText(text);
            if (copied) flash(button);
            else button.textContent = "Select the text to copy";
        });
        return button;
    }

    function renderKit(bundle, key) {
        if (bundle.schema_version !== "PaperBundle.v1" || bundle.work?.citation_key !== key) {
            throw new Error("Unrelated social kit");
        }
        const fragment = document.createDocumentFragment();
        const labels = { bluesky: "Bluesky", mastodon: "Mastodon", linkedin: "LinkedIn", x: "X" };
        for (const [id, name] of Object.entries(labels)) {
            const text = bundle.social.platforms[id];
            if (typeof text !== "string" || !text.trim()) throw new Error("Missing draft");
            const panel = document.createElement("details");
            panel.append(element("summary", name + " · " + Array.from(text).length + " characters"));
            panel.append(element("p", text), copyButton("Copy " + name + " post", text));
            fragment.append(panel);
        }
        const images = document.createElement("details");
        images.append(element("summary", "Images and alt text"));
        for (const path of bundle.media.attachments) {
            const alt = bundle.social.alt_text[path];
            if (!alt || !/^(papers|assets)\/[\w./-]+\.webp$/.test(path) || path.includes("..")) {
                throw new Error("Invalid kit image");
            }
            const name = path.split("/").pop();
            const link = element("a", name);
            link.href = "https://github.com/docxology/docxology/blob/main/" + path;
            const row = document.createElement("div");
            row.append(link, element("p", alt), copyButton("Copy alt text for " + name, alt));
            images.append(row);
        }
        if (bundle.media.attachments.length) fragment.append(images);
        return fragment;
    }

    function setupKit(kit) {
        const details = kit.querySelector("details");
        const output = kit.querySelector(".social-drafts");
        const link = kit.querySelector("[data-social-bundle]");
        if (!link || !details || !output) return;
        details.hidden = false;
        let loaded = false;
        details.addEventListener("toggle", async () => {
            if (loaded || !details.open) return;
            loaded = true;
            output.textContent = "Loading posts…";
            try {
                const response = await fetch(link.href, { mode: "same-origin" });
                if (!response.ok) throw new Error("Kit unavailable");
                output.replaceChildren(renderKit(await response.json(), kit.dataset.workKey));
            } catch {
                output.textContent = "Open Posts and images above to see the complete kit.";
                loaded = false;
            }
        });
    }

    function init() {
        document.querySelectorAll(".social-kit").forEach(setupKit);
        const button = document.getElementById("cite-bibtex-btn");
        if (!button) return;
        button.addEventListener("click", () => {
            const text = readBibtex();
            if (!text) return;
            copyText(text).then((ok) => {
                if (ok) flash(button);
            });
        });
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", init);
    } else {
        init();
    }
})();
