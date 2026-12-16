/* Page accueil - composition sejour */
(function () {
  function isoDate(d) {
    return d.toISOString().slice(0, 10);
  }
  const depart = new Date();
  depart.setDate(depart.getDate() + 14);
  const ret = new Date(depart);
  ret.setDate(ret.getDate() + 3);
  const departDate = document.getElementById("depart_date");
  const returnDate = document.getElementById("return_date");
  if (!departDate || !returnDate) return;
  departDate.value = isoDate(depart);
  returnDate.value = isoDate(ret);

  function syncHidden() {
    const dd = document.getElementById("depart_date").value;
    const dt = document.getElementById("depart_time").value || "08:30";
    const rd = document.getElementById("return_date").value;
    const rt = document.getElementById("return_time").value || "18:30";
    document.getElementById("depart_at").value = dd + "T" + dt;
    document.getElementById("return_at").value = rd + "T" + rt;
  }

  document.getElementById("itinerary-form").addEventListener("submit", syncHidden);
  syncHidden();

  function syncExplore() {
    const explore = document.getElementById("nav-explore");
    if (!explore) return;
    explore.href =
      "/results?from=PAR&city=lyon&interest=culture&depart_at=" +
      encodeURIComponent(document.getElementById("depart_at").value) +
      "&return_at=" +
      encodeURIComponent(document.getElementById("return_at").value);
  }
  syncExplore();
  // header injecte en async : retenter
  setTimeout(syncExplore, 50);
  setTimeout(syncExplore, 200);
})();
