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
      days: Number(q.get("days")) || 4,
      interest: q.get("interest") || "culture",
      from: q.get("from") || "PAR",
    };
  },

  fetchQuote: async function (params) {
    const p = params || this.parseQuery();
    const url =
      "/api/v1/packages/quote?city=" +
      encodeURIComponent(p.city) +
      "&days=" +
      encodeURIComponent(p.days) +
      "&interest=" +
      encodeURIComponent(p.interest) +
      "&from=" +
      encodeURIComponent(p.from);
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
};
