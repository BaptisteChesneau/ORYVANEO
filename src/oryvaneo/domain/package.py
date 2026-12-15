"""Paquet séjour : transport + activités + jours optimisés (démo / contrat API).

Différenciation vs planificateurs grand public :
- coût transport explicite (logique agence)
- activités payantes / gratuites dans le même récap
- métrique « km évités » liée au clustering / ordre de visite
Sans réservation ni paiement réel.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class TransportLeg(BaseModel):
    mode: str = Field(description="train | coach | flight_lowcost | carshare")
    origin: str
    destination: str
    label: str
    price_eur: float
    duration_hours: float


class Activity(BaseModel):
    id: str
    name: str
    kind: str = Field(description="poi_free | museum | tasting | tour | outdoor")
    minutes: int
    price_eur: float = 0.0
    tip: str = ""


class DayPlan(BaseModel):
    day: int
    title: str
    walk_km: float
    activities: list[Activity]
    order_optimized: bool = True

    @property
    def activities_total_eur(self) -> float:
        return round(sum(a.price_eur for a in self.activities), 2)

    @property
    def visit_minutes(self) -> int:
        return sum(a.minutes for a in self.activities)


class PackageQuote(BaseModel):
    """Devis séjour façon agence + USP optimisation spatiale."""

    city: str
    city_label: str
    days: int
    interest: str
    from_code: str
    transport: TransportLeg
    day_plans: list[DayPlan]
    walk_km_total: float
    walk_km_saved_vs_naive: float
    datatourisme_cited: bool = True
    booking_enabled: bool = False

    @property
    def activities_total_eur(self) -> float:
        return round(sum(d.activities_total_eur for d in self.day_plans), 2)

    @property
    def package_total_eur(self) -> float:
        return round(self.transport.price_eur + self.activities_total_eur, 2)

    def summary_dict(self) -> dict:
        return {
            "city": self.city,
            "city_label": self.city_label,
            "days": self.days,
            "interest": self.interest,
            "from_code": self.from_code,
            "transport": self.transport.model_dump(),
            "costs": {
                "transport_eur": self.transport.price_eur,
                "activities_eur": self.activities_total_eur,
                "total_eur": self.package_total_eur,
                "currency": "EUR",
            },
            "optimization": {
                "walk_km_total": self.walk_km_total,
                "walk_km_saved_vs_naive": self.walk_km_saved_vs_naive,
                "clustering": True,
                "shortest_path_per_day": True,
            },
            "datatourisme_cited": self.datatourisme_cited,
            "booking_enabled": self.booking_enabled,
            "day_plans": [
                {
                    **d.model_dump(),
                    "activities_total_eur": d.activities_total_eur,
                    "visit_minutes": d.visit_minutes,
                }
                for d in self.day_plans
            ],
        }




def _a(
    id: str,
    name: str,
    kind: str,
    minutes: int,
    price_eur: float = 0.0,
    tip: str = "",
) -> Activity:
    return Activity(id=id, name=name, kind=kind, minutes=minutes, price_eur=price_eur, tip=tip)


# --- Fixtures démo (remplacées plus tard par DATAtourisme + Neo4j + tarifs) ---

_CITY_LABELS = {
    "lyon": "Lyon",
    "nantes": "Nantes",
    "bordeaux": "Bordeaux",
    "marseille": "Marseille",
}

_TRANSPORT: dict[str, TransportLeg] = {
    "lyon": TransportLeg(
        mode="train",
        origin="PAR",
        destination="LYS",
        label="Train Paris → Lyon (AR)",
        price_eur=78.0,
        duration_hours=2.0,
    ),
    "nantes": TransportLeg(
        mode="train",
        origin="PAR",
        destination="NTE",
        label="Train Paris → Nantes (AR)",
        price_eur=64.0,
        duration_hours=2.2,
    ),
    "bordeaux": TransportLeg(
        mode="train",
        origin="PAR",
        destination="BOD",
        label="Train Paris → Bordeaux (AR)",
        price_eur=89.0,
        duration_hours=2.1,
    ),
    "marseille": TransportLeg(
        mode="train",
        origin="PAR",
        destination="MRS",
        label="Train Paris → Marseille (AR)",
        price_eur=95.0,
        duration_hours=3.2,
    ),
}

_DAYS: dict[str, list[DayPlan]] = {
    "lyon": [
        DayPlan(
            day=1,
            title="Presqu’île & musées",
            walk_km=2.4,
            activities=[
                _a("ly1", "Place Bellecour", "poi_free", 30, 0, "Départ central"),
                _a("ly2", "Musée des Beaux-Arts", "museum", 90, 9, "Collections"),
                _a("ly3", "Opéra de Lyon", "poi_free", 40, 0, "Façade & place"),
            ],
        ),
        DayPlan(
            day=2,
            title="Vieux Lyon",
            walk_km=3.1,
            activities=[
                _a("ly4", "Cathédrale Saint-Jean", "poi_free", 45, 0, "Horloge"),
                _a("ly5", "Traboules guidées", "tour", 60, 12, "Passages"),
                _a("ly6", "Théâtre romain Fourvière", "poi_free", 75, 0, "Panorama"),
            ],
        ),
        DayPlan(
            day=3,
            title="Croix-Rousse",
            walk_km=2.8,
            activities=[
                _a("ly7", "Gros Caillou", "poi_free", 25, 0, "Vue Rhône"),
                _a("ly8", "Maison des Canuts", "museum", 70, 8, "Histoire soie"),
                _a("ly9", "Mur des Canuts", "poi_free", 35, 0, "Fresque"),
            ],
        ),
        DayPlan(
            day=4,
            title="Confluence",
            walk_km=2.2,
            activities=[
                _a("ly10", "Musée des Confluences", "museum", 100, 12, "Expo"),
                _a("ly11", "Quais Saône", "outdoor", 50, 0, "Balade"),
                _a("ly12", "Place Nautique", "poi_free", 40, 0, "Fin de parcours"),
            ],
        ),
    ],
    "nantes": [
        DayPlan(
            day=1,
            title="Château & centre",
            walk_km=2.0,
            activities=[
                _a("na1", "Château des Ducs", "museum", 90, 10, "Histoire"),
                _a("na2", "Cathédrale", "poi_free", 40, 0, "Nef"),
                _a("na3", "Passage Pommeraye", "poi_free", 35, 0, "Galerie"),
            ],
        ),
        DayPlan(
            day=2,
            title="Machines & île",
            walk_km=2.6,
            activities=[
                _a("na4", "Éléphant des Machines", "tour", 60, 9, "Spectacle"),
                _a("na5", "Carrousel des Mondes Marins", "tour", 50, 9, "Île"),
                _a("na6", "Quais de Loire", "outdoor", 40, 0, "Promenade"),
            ],
        ),
        DayPlan(
            day=3,
            title="Jardins",
            walk_km=2.3,
            activities=[
                _a("na7", "Jardin des Plantes", "outdoor", 70, 0, "Serres"),
                _a("na8", "Musée d’arts", "museum", 80, 8, "Collections"),
                _a("na9", "Place Royale", "poi_free", 25, 0, "Fontaine"),
            ],
        ),
    ],
    "bordeaux": [
        DayPlan(
            day=1,
            title="Miroir d’eau",
            walk_km=1.8,
            activities=[
                _a("bo1", "Place de la Bourse", "poi_free", 40, 0, "Photo"),
                _a("bo2", "Miroir d’eau", "poi_free", 30, 0, "Reflet"),
                _a("bo3", "Visite Grand Théâtre", "tour", 45, 11, "Colonnes"),
            ],
        ),
        DayPlan(
            day=2,
            title="Chartrons",
            walk_km=2.5,
            activities=[
                _a("bo4", "Rue Notre-Dame", "poi_free", 50, 0, "Antiquaires"),
                _a("bo5", "CAPC musée", "museum", 80, 8, "Contemporain"),
                _a("bo6", "Quais des Chartrons", "outdoor", 40, 0, "Balade"),
            ],
        ),
        DayPlan(
            day=3,
            title="Saint-Michel",
            walk_km=2.1,
            activities=[
                _a("bo7", "Basilique Saint-Michel", "poi_free", 45, 0, "Flèche"),
                _a("bo8", "Dégustation marché Capucins", "tasting", 60, 18, "Goûts"),
                _a("bo9", "Porte Cailhau", "poi_free", 30, 0, "Rempart"),
            ],
        ),
        DayPlan(
            day=4,
            title="Rive droite",
            walk_km=3.0,
            activities=[
                _a("bo10", "Pont de pierre", "poi_free", 25, 0, "Panorama"),
                _a("bo11", "Darwin écosystème", "poi_free", 70, 0, "Lieu hybride"),
                _a("bo12", "Jardin botanique", "outdoor", 55, 0, "Pause verte"),
            ],
        ),
        DayPlan(
            day=5,
            title="Cité du Vin",
            walk_km=2.4,
            activities=[
                _a("bo13", "Cité du Vin", "museum", 120, 22, "Immersif"),
                _a("bo14", "Bassins à flot", "poi_free", 45, 0, "Quartier"),
                _a("bo15", "Hangar 14", "poi_free", 35, 0, "Fin"),
            ],
        ),
    ],
    "marseille": [
        DayPlan(
            day=1,
            title="Vieux-Port",
            walk_km=3.2,
            activities=[
                _a("ma1", "Vieux-Port", "poi_free", 40, 0, "Cœur"),
                _a("ma2", "MuCEM", "museum", 90, 11, "Musée & fort"),
                _a("ma3", "Notre-Dame de la Garde", "poi_free", 70, 0, "Vue 360°"),
            ],
        ),
        DayPlan(
            day=2,
            title="Panier",
            walk_km=2.0,
            activities=[
                _a("ma4", "Le Panier", "poi_free", 60, 0, "Rues"),
                _a("ma5", "Vieille Charité", "museum", 50, 7, "Cour"),
                _a("ma6", "Cathédrale Major", "poi_free", 40, 0, "Dômes"),
            ],
        ),
        DayPlan(
            day=3,
            title="Corniche",
            walk_km=2.7,
            activities=[
                _a("ma7", "Corniche Kennedy", "outdoor", 55, 0, "Mer"),
                _a("ma8", "Vallon des Auffes", "poi_free", 45, 0, "Petit port"),
                _a("ma9", "Croisière calanques (demi)", "tour", 90, 29, "Option mer"),
            ],
        ),
    ],
}


def build_demo_quote(
    city: str = "lyon",
    days: int = 4,
    interest: str = "culture",
    from_code: str = "PAR",
) -> PackageQuote:
    """Construit un devis démo (fixtures). Remplacer par services ingestion/ML."""
    key = city if city in _DAYS else "lyon"
    plans = _DAYS[key][: max(1, min(days, len(_DAYS[key])))]
    transport = _TRANSPORT[key].model_copy()
    transport.origin = from_code
    walk_total = round(sum(p.walk_km for p in plans), 2)
    saved = round(max(0.8, walk_total * 0.22), 2)
    return PackageQuote(
        city=key,
        city_label=_CITY_LABELS[key],
        days=len(plans),
        interest=interest,
        from_code=from_code,
        transport=transport,
        day_plans=plans,
        walk_km_total=walk_total,
        walk_km_saved_vs_naive=saved,
    )
