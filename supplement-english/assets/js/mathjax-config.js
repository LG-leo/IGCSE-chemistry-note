// Local MathJax configuration for the IGCSE Chemistry notes.
// pymdownx.arithmatex (generic mode) emits \( ... \) and \[ ... \]; MathJax then
// typesets them client-side from the locally hosted tex-svg bundle.
// No CDN, no web font: the site must render offline / behind the GFW.
window.MathJax = {
  tex: {
    inlineMath: [["\\(", "\\)"]],
    displayMath: [["\\[", "\\]"]],
    processEscapes: true,
    processEnvironments: true
  },
  svg: {
    fontCache: "local"
  },
  options: {
    // canonical pymdownx.arithmatex + MathJax v3 pairing:
    // skip everything except the wrappers arithmatex generates
    ignoreHtmlClass: ".*|",
    processHtmlClass: "arithmatex",
    // speech rule engine would be fetched from a CDN on demand -> keep it off
    sre: {
      speech: "none"
    }
  }
};

// Re-typeset after Material's instant navigation swaps the document body.
// Guarded twice: document$ only exists inside MkDocs Material, and MathJax may
// still be loading when this runs.
(function () {
  if (typeof window.document$ !== "undefined" && window.document$.subscribe) {
    window.document$.subscribe(function () {
      if (window.MathJax && window.MathJax.typesetPromise) {
        window.MathJax.typesetPromise().catch(function () {});
      }
    });
  }
})();
