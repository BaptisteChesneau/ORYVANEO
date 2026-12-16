/* Charge header.html et footer.html (partials HTML) */
(async function () {
  async function inject(selector, url, after) {
    const host = document.querySelector(selector);
    if (!host) return null;
    const res = await fetch(url);
    if (!res.ok) throw new Error("partial " + url);
    host.outerHTML = await res.text();
    if (after) after();
  }

  const page = document.body.getAttribute("data-page") || "";
  const home = document.body.getAttribute("data-home") === "true";

  await inject("#site-header", "/static/partials/header.html", function () {
    const header = document.querySelector('[data-partial="header"]');
    if (!header) return;
    if (home) header.classList.add("is-home");
    header.querySelectorAll("nav a").forEach(function (a) {
      const href = a.getAttribute("href") || "";
      if (
        (page === "comment-ca-marche" && href.indexOf("comment-ca-marche") !== -1) ||
        (page === "exemples" && href.indexOf("exemples") !== -1) ||
        (page === "index" && href === "/" && a.textContent.trim() === "Composer") ||
        (page === "results" && href.indexOf("results") !== -1) ||
        (page === "mentions-legales" && href.indexOf("mentions") !== -1) ||
        (page === "rgpd" && href.indexOf("rgpd") !== -1) ||
        (page === "cookies" && href.indexOf("cookies") !== -1)
      ) {
        a.classList.add("is-active");
      }
    });
  });

  await inject("#site-footer", "/static/partials/footer.html");
})();
