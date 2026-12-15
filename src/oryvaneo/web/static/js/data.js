/* Client démo — charge le devis via API (source Python domain/). */
window.ORYVANEO = {
  cityLabels: {
    lyon: "Lyon",
    nantes: "Nantes",
    bordeaux: "Bordeaux",
    marseille: "Marseille",
  },
  interestLabels: {
    culture: "Culture",
    gastro: "Gastronomie",
    nature: "Nature",
    mix: "Mix",
  },
  fromLabels: { PAR: "Paris", LYS: "Lyon", NCE: "Nice", TLS: "Toulouse" },

  parseQuery: function () {
    const q = new URLSearchParams(location.search);
    return {
      city: q.get("city") || "lyon",
      days: q.get("days") ? Number(q.get("days")) : null,
      interest: q.get("interest") || "culture",
      from: q.get("from") || "PAR",
      depart_at: q.get("depart_at") || "",
      return_at: q.get("return_at") || "",
    };
  },

  fetchQuote: async function (params) {
    const p = params || this.parseQuery();
    const url = new URL("/api/v1/packages/quote", location.origin);
    url.searchParams.set("city", p.city);
    url.searchParams.set("interest", p.interest);
    url.searchParams.set("from", p.from);
    if (p.days) url.searchParams.set("days", String(p.days));
    if (p.depart_at) url.searchParams.set("depart_at", p.depart_at);
    if (p.return_at) url.searchParams.set("return_at", p.return_at);
    const res = await fetch(url);
    if (!res.ok) throw new Error("quote failed");
    return res.json();
  },

  eur: function (n) {
    return (
      Number(n).toLocaleString("fr-FR", {
        minimumFractionDigits: 0,
        maximumFractionDigits: 0,
      }) + " €"
    );
  },

  formatSchedule: function (iso) {
    if (!iso) return "—";
    const d = new Date(iso);
    if (Number.isNaN(d.getTime())) return iso;
    return d.toLocaleString("fr-FR", {
      weekday: "short",
      day: "2-digit",
      month: "short",
      hour: "2-digit",
      minute: "2-digit",
    });
  },
};
