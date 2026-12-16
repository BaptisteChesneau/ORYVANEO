/* Page exemples - liens devis avec dates */
(function () {
  function isoDate(d) {
    return d.toISOString().slice(0, 10);
  }

  document.querySelectorAll("#examples .example").forEach(function (el) {
    el.addEventListener("click", function (e) {
      e.preventDefault();
      const days = Number(el.getAttribute("data-days") || "4");
      const d0 = new Date();
      d0.setDate(d0.getDate() + 14);
      const d1 = new Date(d0);
      d1.setDate(d1.getDate() + days - 1);
      const qs =
        "from=PAR&city=" +
        el.getAttribute("data-city") +
        "&interest=" +
        el.getAttribute("data-interest") +
        "&depart_at=" +
        encodeURIComponent(isoDate(d0) + "T08:30") +
        "&return_at=" +
        encodeURIComponent(isoDate(d1) + "T18:30");
      location.href = "/results?" + qs;
    });
  });
})();
