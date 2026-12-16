/* Page accueil - composition sejour */
(function () {
  function isoDate(d) {
    return d.toISOString().slice(0, 10);
  }
  const depart = new Date();
  depart.setDate(depart.getDate() + 14);
  const ret = new Date(depart);
  ret.setDate(ret.getDate() + 3);
  document.getElementById("depart_date").value = isoDate(depart);
  document.getElementById("return_date").value = isoDate(ret);

  function syncHidden() {
    const dd = document.getElementById("depart_date").value;
    const dt = document.getElementById("depart_time").value || "08:30";
    const rd = document.getElementById("return_date").value;
    const rt = document.getElementById("return_time").value || "18:30";
    document.getElementById("depart_at").value = dd + "T" + dt;
    document.getElementById("return_at").value = rd + "T" + rt;
  }

  document.getElementById("itinerary-form").addEventListener("submit", function () {
    syncHidden();
  });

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

  syncHidden();
  document.getElementById("nav-explore").href =
    "/results?from=PAR&city=lyon&interest=culture&depart_at=" +
    encodeURIComponent(document.getElementById("depart_at").value) +
    "&return_at=" +
    encodeURIComponent(document.getElementById("return_at").value);
})();
