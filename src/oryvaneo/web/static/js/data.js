/* Données fictives budget — front démo ORYVANEO (pas de backend métier). */
window.ORYVANEO = {
  destinations: [
    {
      id: "val",
      city: "Valence",
      country: "Espagne",
      nights: 7,
      transport: "Vol",
      lodging: "Appartement",
      transportPrice: 129,
      lodgingPrice: 242,
      score: "A",
      carbon: "28 kg CO₂/€",
      transportDetail:
        "Vol low-cost Paris CDG → Valence · aller ven. 06:55 · retour dim. 21:10 · direct.",
      lodgingDetail: "Studio Ruzafa · cuisine · 2 pers. · 7 nuits.",
    },
    {
      id: "opo",
      city: "Porto",
      country: "Portugal",
      nights: 7,
      transport: "Vol",
      lodging: "Studio",
      transportPrice: 145,
      lodgingPrice: 253,
      score: "A",
      carbon: "31 kg CO₂/€",
      transportDetail:
        "Vol Paris ORY → Porto · aller ven. 09:20 · retour dim. 18:40 · direct.",
      lodgingDetail: "Studio Ribeira · vue fleuve · 2 pers. · 7 nuits.",
    },
    {
      id: "lis",
      city: "Lisbonne",
      country: "Portugal",
      nights: 7,
      transport: "Train",
      lodging: "Hôtel",
      transportPrice: 168,
      lodgingPrice: 244,
      score: "A",
      carbon: "35 kg CO₂/€",
      transportDetail:
        "Train de nuit Paris → Lisbonne · départ ven. 18:40 · retour dim. 07:15 · 1 correspondance.",
      lodgingDetail: "Hôtel Bairro · chambre double · 7 nuits · note 8,2/10.",
    },
    {
      id: "bcn",
      city: "Barcelone",
      country: "Espagne",
      nights: 7,
      transport: "Vol",
      lodging: "Hostel",
      transportPrice: 98,
      lodgingPrice: 347,
      score: "B",
      carbon: "42 kg CO₂/€",
      transportDetail:
        "Vol Paris → Barcelone · aller ven. 07:10 · retour dim. 22:05 · direct.",
      lodgingDetail: "Hostel Gothic · lit double privé · 7 nuits.",
    },
    {
      id: "ath",
      city: "Athènes",
      country: "Grèce",
      nights: 7,
      transport: "Vol",
      lodging: "Studio",
      transportPrice: 189,
      lodgingPrice: 297,
      score: "B",
      carbon: "48 kg CO₂/€",
      transportDetail:
        "Vol Paris → Athènes · 1 escale · aller ven. 11:30 · retour dim. 23:50.",
      lodgingDetail: "Studio Exarchia · 2 pers. · 7 nuits.",
    },
    {
      id: "prg",
      city: "Prague",
      country: "Tchéquie",
      nights: 5,
      transport: "Vol",
      lodging: "Hôtel",
      transportPrice: 112,
      lodgingPrice: 195,
      score: "A",
      carbon: "26 kg CO₂/€",
      transportDetail:
        "Vol Paris → Prague · direct · aller jeu. 08:15 · retour mar. 19:40.",
      lodgingDetail: "Hôtel Vinohrady · chambre twin · 5 nuits.",
    },
  ],
  fromLabels: { PAR: "Paris", LYS: "Lyon", NCE: "Nice", TLS: "Toulouse" },
};

window.ORYVANEO.total = function (d) {
  return d.transportPrice + d.lodgingPrice;
};

window.ORYVANEO.parseQuery = function () {
  const q = new URLSearchParams(location.search);
  const budget = Number(q.get("budget")) || 450;
  const from = q.get("from") || "PAR";
  const nights = Number(q.get("nights")) || 7;
  return { budget, from, nights };
};

window.ORYVANEO.filterSort = function (budget, nights) {
  return this.destinations
    .filter(
      (d) => this.total(d) <= budget && (nights ? Math.abs(d.nights - nights) <= 2 : true),
    )
    .sort((a, b) => this.total(a) - this.total(b));
};

window.ORYVANEO.byId = function (id) {
  return this.destinations.find((d) => d.id === id) || this.destinations[2];
};
