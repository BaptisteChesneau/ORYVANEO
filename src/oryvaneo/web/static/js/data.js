/* Données fictives itinéraire — démo ORYVANEO (pas de backend métier). */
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
  /* Itinéraires démo par ville (jours = listes ordonnées de POI) */
  itineraries: {
    lyon: [
      {
        day: 1,
        title: "Presqu’île & musées",
        pois: [
          { id: "ly1", name: "Place Bellecour", minutes: 30, tip: "Point de départ central" },
          { id: "ly2", name: "Musée des Beaux-Arts", minutes: 90, tip: "Collections classiques" },
          { id: "ly3", name: "Opéra de Lyon", minutes: 40, tip: "Façade & place" },
        ],
        walkKm: 2.4,
      },
      {
        day: 2,
        title: "Vieux Lyon",
        pois: [
          { id: "ly4", name: "Cathédrale Saint-Jean", minutes: 45, tip: "Horloge astronomique" },
          { id: "ly5", name: "Traboules du quartier", minutes: 60, tip: "Passages secrets" },
          { id: "ly6", name: "Théâtre romain Fourvière", minutes: 75, tip: "Panorama ville" },
        ],
        walkKm: 3.1,
      },
      {
        day: 3,
        title: "Croix-Rousse",
        pois: [
          { id: "ly7", name: "Gros Caillou", minutes: 25, tip: "Vue Rhône" },
          { id: "ly8", name: "Maison des Canuts", minutes: 70, tip: "Histoire soie" },
          { id: "ly9", name: "Mur des Canuts", minutes: 35, tip: "Fresque urbaine" },
        ],
        walkKm: 2.8,
      },
      {
        day: 4,
        title: "Confluence",
        pois: [
          { id: "ly10", name: "Musée des Confluences", minutes: 100, tip: "Architecture & expo" },
          { id: "ly11", name: "Quais Saône", minutes: 50, tip: "Balade bord d’eau" },
          { id: "ly12", name: "Place Nautique", minutes: 40, tip: "Fin de parcours" },
        ],
        walkKm: 2.2,
      },
    ],
    nantes: [
      {
        day: 1,
        title: "Château & centre",
        pois: [
          { id: "na1", name: "Château des Ducs", minutes: 90, tip: "Histoire de la ville" },
          { id: "na2", name: "Cathédrale", minutes: 40, tip: "Nef gothique" },
          { id: "na3", name: "Passage Pommeraye", minutes: 35, tip: "Galerie XIXe" },
        ],
        walkKm: 2.0,
      },
      {
        day: 2,
        title: "Machines & île",
        pois: [
          { id: "na4", name: "Éléphant des Machines", minutes: 60, tip: "Spectacle mécanique" },
          { id: "na5", name: "Carrousel des Mondes Marins", minutes: 50, tip: "Sur l’île" },
          { id: "na6", name: "Quais de Loire", minutes: 40, tip: "Promenade" },
        ],
        walkKm: 2.6,
      },
      {
        day: 3,
        title: "Jardins",
        pois: [
          { id: "na7", name: "Jardin des Plantes", minutes: 70, tip: "Serres & allées" },
          { id: "na8", name: "Musée d’arts", minutes: 80, tip: "Collections" },
          { id: "na9", name: "Place Royale", minutes: 25, tip: "Fontaine" },
        ],
        walkKm: 2.3,
      },
    ],
    bordeaux: [
      {
        day: 1,
        title: "Miroir d’eau",
        pois: [
          { id: "bo1", name: "Place de la Bourse", minutes: 40, tip: "Classique photo" },
          { id: "bo2", name: "Miroir d’eau", minutes: 30, tip: "Effet reflet" },
          { id: "bo3", name: "Grand Théâtre", minutes: 45, tip: "Façade colonnes" },
        ],
        walkKm: 1.8,
      },
      {
        day: 2,
        title: "Chartrons",
        pois: [
          { id: "bo4", name: "Rue Notre-Dame", minutes: 50, tip: "Antiquaires" },
          { id: "bo5", name: "CAPC musée", minutes: 80, tip: "Art contemporain" },
          { id: "bo6", name: "Quais des Chartrons", minutes: 40, tip: "Balade" },
        ],
        walkKm: 2.5,
      },
      {
        day: 3,
        title: "Saint-Michel",
        pois: [
          { id: "bo7", name: "Basilique Saint-Michel", minutes: 45, tip: "Flèche" },
          { id: "bo8", name: "Marché des Capucins", minutes: 60, tip: "Goûts locaux" },
          { id: "bo9", name: "Porte Cailhau", minutes: 30, tip: "Rempart" },
        ],
        walkKm: 2.1,
      },
      {
        day: 4,
        title: "Rive droite",
        pois: [
          { id: "bo10", name: "Pont de pierre", minutes: 25, tip: "Vue panorama" },
          { id: "bo11", name: "Darwin écosystème", minutes: 70, tip: "Lieu hybride" },
          { id: "bo12", name: "Jardin botanique", minutes: 55, tip: "Pause verte" },
        ],
        walkKm: 3.0,
      },
      {
        day: 5,
        title: "Cité du Vin",
        pois: [
          { id: "bo13", name: "Cité du Vin", minutes: 120, tip: "Parcours immersif" },
          { id: "bo14", name: "Bassins à flot", minutes: 45, tip: "Quartier neuf" },
          { id: "bo15", name: "Hangar 14", minutes: 35, tip: "Fin de séjour" },
        ],
        walkKm: 2.4,
      },
    ],
    marseille: [
      {
        day: 1,
        title: "Vieux-Port",
        pois: [
          { id: "ma1", name: "Vieux-Port", minutes: 40, tip: "Cœur de ville" },
          { id: "ma2", name: "MuCEM", minutes: 90, tip: "Musée & fort" },
          { id: "ma3", name: "Notre-Dame de la Garde", minutes: 70, tip: "Vue 360°" },
        ],
        walkKm: 3.2,
      },
      {
        day: 2,
        title: "Panier",
        pois: [
          { id: "ma4", name: "Le Panier", minutes: 60, tip: "Rues colorées" },
          { id: "ma5", name: "Vieille Charité", minutes: 50, tip: "Cour & musées" },
          { id: "ma6", name: "Cathédrale Major", minutes: 40, tip: "Dômes" },
        ],
        walkKm: 2.0,
      },
      {
        day: 3,
        title: "Corniche",
        pois: [
          { id: "ma7", name: "Corniche Kennedy", minutes: 55, tip: "Mer & falaises" },
          { id: "ma8", name: "Vallon des Auffes", minutes: 45, tip: "Petit port" },
          { id: "ma9", name: "Plage des Catalans", minutes: 35, tip: "Pause" },
        ],
        walkKm: 2.7,
      },
    ],
  },
};

window.ORYVANEO.parseQuery = function () {
  const q = new URLSearchParams(location.search);
  const city = q.get("city") || "lyon";
  const days = Number(q.get("days")) || 4;
  const interest = q.get("interest") || "culture";
  return { city, days, interest };
};

window.ORYVANEO.getItinerary = function (city, days) {
  const all = this.itineraries[city] || this.itineraries.lyon;
  return all.slice(0, Math.min(days, all.length));
};

window.ORYVANEO.dayById = function (city, dayNum) {
  const days = this.itineraries[city] || this.itineraries.lyon;
  return days.find((d) => String(d.day) === String(dayNum)) || days[0];
};
