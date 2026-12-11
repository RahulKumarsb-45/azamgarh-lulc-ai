"""Page: Research Papers & Data Sources — Exact Original 5-Page PDF Viewer."""
from __future__ import annotations

import base64
import sys
from pathlib import Path

# Reliably ensure repository root and dashboard directory are on sys.path
_current_file = Path(__file__).resolve()
_repo_root = _current_file.parent.parent.parent
for _cand in [
    _repo_root,
    _current_file.parent.parent,
    Path.cwd(),
    Path.cwd().parent,
]:
    if (_cand / "dashboard" / "data_loader.py").is_file():
        _repo_root = _cand
        if str(_cand) not in sys.path:
            sys.path.insert(0, str(_cand))
        if str(_cand / "dashboard") not in sys.path:
            sys.path.insert(0, str(_cand / "dashboard"))
        break

import streamlit as st
import streamlit.components.v1 as components

try:
    from dashboard.data_loader import render_sidebar
except (ImportError, ModuleNotFoundError):
    from data_loader import render_sidebar


PDF_FILENAME = "Azamgarh_LULC_Research_Papers_and_Data_Links.pdf"
PDF_RELATIVE_PATH = Path("dashboard/assets") / PDF_FILENAME


def get_research_pdf_path() -> Path:
    """Resolve the path to the original Research Papers & Data Sources PDF."""
    candidates = [
        _repo_root / PDF_RELATIVE_PATH,
        Path(PDF_RELATIVE_PATH),
        Path(__file__).resolve().parent.parent / "assets" / PDF_FILENAME,
    ]
    for cand in candidates:
        if cand.is_file():
            return cand
    return candidates[0]


def _build_pdfjs_viewer_html(pdf_b64: str) -> str:
    """Build a self-contained PDF.js viewer that renders all pages with clickable links."""
    return f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8" />
  <style>
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      padding: 0;
      background: #f1f5f9;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }}
    .toolbar {{
      position: sticky;
      top: 0;
      z-index: 100;
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 10px 16px;
      background: #0f172a;
      color: #f8fafc;
      font-size: 13px;
      border-bottom: 1px solid #334155;
    }}
    .toolbar-controls {{
      display: flex;
      align-items: center;
      gap: 8px;
    }}
    .toolbar button {{
      background: #1e293b;
      color: #f8fafc;
      border: 1px solid #475569;
      border-radius: 4px;
      padding: 4px 10px;
      cursor: pointer;
      font-size: 12px;
    }}
    .toolbar button:hover {{
      background: #334155;
    }}
    #pdf-container {{
      display: flex;
      flex-direction: column;
      align-items: center;
      padding: 16px 12px 28px 12px;
      gap: 18px;
    }}
    .page-wrapper {{
      position: relative;
      background: #ffffff;
      box-shadow: 0 2px 10px rgba(15, 23, 42, 0.14);
      border: 1px solid #cbd5e1;
    }}
    .page-wrapper canvas {{
      display: block;
    }}
    .annotation-layer {{
      position: absolute;
      left: 0;
      top: 0;
      right: 0;
      bottom: 0;
      overflow: hidden;
    }}
    .annotation-layer a {{
      position: absolute;
      display: block;
      cursor: pointer;
      background: rgba(37, 136, 216, 0.0);
      transition: background 0.15s ease;
    }}
    .annotation-layer a:hover {{
      background: rgba(37, 136, 216, 0.14);
      outline: 1px solid rgba(37, 136, 216, 0.45);
    }}
    .status-msg {{
      padding: 20px;
      color: #334155;
      font-size: 14px;
      text-align: center;
    }}
  </style>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
</head>
<body>
  <div class="toolbar">
    <div>
      <strong>📄 Azamgarh_LULC_Research_Papers_and_Data_Links.pdf</strong>
      <span id="page-count-label" style="margin-left:10px; color:#94a3b8;">Loading pages...</span>
    </div>
    <div class="toolbar-controls">
      <button onclick="changeZoom(-0.15)">➖ Zoom Out</button>
      <span id="zoom-label">100%</span>
      <button onclick="changeZoom(0.15)">➕ Zoom In</button>
    </div>
  </div>
  <div id="pdf-container">
    <div class="status-msg" id="loading-msg">Loading original 5-page PDF document...</div>
  </div>
  <div id="fallback-container" style="display:none; padding: 12px;">
    <embed src="data:application/pdf;base64,{pdf_b64}" type="application/pdf" width="100%" height="880px" />
  </div>

  <script>
    const pdfBase64 = "{pdf_b64}";
    let pdfDoc = null;
    let currentScale = 1.35;

    function base64ToUint8Array(base64) {{
      const binary = atob(base64);
      const len = binary.length;
      const bytes = new Uint8Array(len);
      for (let i = 0; i < len; i++) {{
        bytes[i] = binary.charCodeAt(i);
      }}
      return bytes;
    }}

    async function renderAllPages() {{
      const container = document.getElementById("pdf-container");
      container.innerHTML = "";
      document.getElementById("zoom-label").textContent = Math.round((currentScale / 1.35) * 100) + "%";
      document.getElementById("page-count-label").textContent = `(${{pdfDoc.numPages}} Pages)`;

      const dpr = window.devicePixelRatio || 1;

      for (let pageNum = 1; pageNum <= pdfDoc.numPages; pageNum++) {{
        const page = await pdfDoc.getPage(pageNum);
        const viewport = page.getViewport({{ scale: currentScale }});

        const wrapper = document.createElement("div");
        wrapper.className = "page-wrapper";
        wrapper.style.width = viewport.width + "px";
        wrapper.style.height = viewport.height + "px";

        const canvas = document.createElement("canvas");
        canvas.width = Math.floor(viewport.width * dpr);
        canvas.height = Math.floor(viewport.height * dpr);
        canvas.style.width = viewport.width + "px";
        canvas.style.height = viewport.height + "px";

        const ctx = canvas.getContext("2d");
        ctx.scale(dpr, dpr);

        wrapper.appendChild(canvas);

        const annotLayer = document.createElement("div");
        annotLayer.className = "annotation-layer";
        wrapper.appendChild(annotLayer);

        container.appendChild(wrapper);

        await page.render({{ canvasContext: ctx, viewport: viewport }}).promise;

        // Render clickable hyperlink annotations from the original PDF
        const annotations = await page.getAnnotations();
        for (const annot of annotations) {{
          if (annot.subtype === "Link" && annot.url) {{
            const rect = viewport.convertToViewportRectangle(annot.rect);
            const x1 = Math.min(rect[0], rect[2]);
            const y1 = Math.min(rect[1], rect[3]);
            const w = Math.abs(rect[2] - rect[0]);
            const h = Math.abs(rect[3] - rect[1]);

            const link = document.createElement("a");
            link.href = annot.url;
            link.target = "_blank";
            link.rel = "noopener noreferrer";
            link.title = annot.url;
            link.style.left = x1 + "px";
            link.style.top = y1 + "px";
            link.style.width = w + "px";
            link.style.height = h + "px";
            annotLayer.appendChild(link);
          }}
        }}
      }}
    }}

    function changeZoom(delta) {{
      if (!pdfDoc) return;
      currentScale = Math.min(2.4, Math.max(0.75, currentScale + delta));
      renderAllPages();
    }}

    (async function init() {{
      try {{
        if (typeof pdfjsLib === "undefined") {{
          throw new Error("PDF.js library unavailable");
        }}
        pdfjsLib.GlobalWorkerOptions.workerSrc =
          "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js";
        const data = base64ToUint8Array(pdfBase64);
        pdfDoc = await pdfjsLib.getDocument({{ data: data }}).promise;
        await renderAllPages();
      }} catch (err) {{
        document.getElementById("pdf-container").style.display = "none";
        document.getElementById("fallback-container").style.display = "block";
        document.getElementById("page-count-label").textContent = "(Fallback Viewer)";
      }}
    }})();
  </script>
</body>
</html>
"""


def render_research_papers_and_data_sources_page():
    """Render the dedicated Research Papers & Data Sources PDF page."""
    render_sidebar()
    st.markdown('<div class="page-title">📚 Research Papers & Data Sources</div>', unsafe_allow_html=True)

    pdf_path = get_research_pdf_path()
    if not pdf_path.is_file():
        st.error(f"Original PDF file not found at `{PDF_RELATIVE_PATH.as_posix()}`.")
        return

    pdf_bytes = pdf_path.read_bytes()
    pdf_size_kb = len(pdf_bytes) / 1024.0

    col_dl, col_info = st.columns([2, 5])
    with col_dl:
        st.download_button(
            label=f"📥 Download Original PDF ({pdf_size_kb:.1f} KB)",
            data=pdf_bytes,
            file_name=PDF_FILENAME,
            mime="application/pdf",
            use_container_width=True,
        )
    with col_info:
        st.caption(
            f"Original 5-page reference document (`{PDF_RELATIVE_PATH.as_posix()}`). "
            "All hyperlinks inside the embedded PDF remain clickable."
        )

    pdf_b64 = base64.b64encode(pdf_bytes).decode("utf-8")
    viewer_html = _build_pdfjs_viewer_html(pdf_b64)
    components.html(viewer_html, height=960, scrolling=True)


if __name__ == "__main__":
    render_research_papers_and_data_sources_page()
