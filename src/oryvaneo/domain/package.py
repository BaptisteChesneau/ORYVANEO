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
                Activity(id="ly1", name="Place Bellecour", kind="poi_free", minutes=30, price_eur=0, tip="Départ central"),
                Activity(id="ly2", name="Musée des Beaux-Arts", kind="museum", minutes=90, price_eur=9, tip="Collections"),
                Activity(id="ly3", name="Opéra de Lyon", kind="poi_free", minutes=40, price_eur=0, tip="Façade & place"),
            ],
        ),
        DayPlan(
            day=2,
            title="Vieux Lyon",
            walk_km=3.1,
            activities=[
                Activity(id="ly4", name="Cathédrale Saint-Jean", kind="poi_free", minutes=45, price_eur=0, tip="Horloge"),
                Activity(id="ly5", name="Traboules guidées", kind="tour", minutes=60, price_eur=12, tip="Passages"),
                Activity(id="ly6", name="Théâtre romain Fourvière", kind="poi_free", minutes=75, price_eur=0, tip="Panorama"),
            ],
        ),
        DayPlan(
            day=3,
            title="Croix-Rousse",
            walk_km=2.8,
            activities=[
                Activity(id="ly7", name="Gros Caillou", kind="poi_free", minutes=25, price_eur=0, tip="Vue Rhône"),
                Activity(id="ly8", name="Maison des Canuts", kind="museum", minutes=70, price_eur=8, tip="Histoire soie"),
                Activity(id="ly9", name="Mur des Canuts", kind="poi_free", minutes=35, price_eur=0, tip="Fresque"),
            ],
        ),
        DayPlan(
            day=4,
            title="Confluence",
            walk_km=2.2,
            activities=[
                Activity(id="ly10", name="Musée des Confluences", kind="museum", minutes=100, price_eur=12, tip="Expo"),
                Activity(id="ly11", name="Quais Saône", kind="outdoor", minutes=50, price_eur=0, tip="Balade"),
                Activity(id="ly12", name="Place Nautique", kind="poi_free", minutes=40, price_eur=0, tip="Fin de parcours"),
            ],
        ),
    ],
    "nantes": [
        DayPlan(
            day=1,
            title="Château & centre",
            walk_km=2.0,
            activities=[
                Activity(id="na1", name="Château des Ducs", kind="museum", minutes=90, price_eur=10, tip="Histoire"),
                Activity(id="na2", name="Cathédrale", kind="poi_free", minutes=40, price_eur=0, tip="Nef"),
                Activity(id="na3", name="Passage Pommeraye", kind="poi_free", minutes=35, price_eur=0, tip="Galerie"),
            ],
        ),
        DayPlan(
            day=2,
            title="Machines & île",
            walk_km=2.6,
            activities=[
                Activity(id="na4", name="Éléphant des Machines", kind="tour", minutes=60, price_eur=9, tip="Spectacle"),
                Activity(id="na5", name="Carrousel des Mondes Marins", kind="tour", minutes=50, price_eur=9, tip="Île"),
                Activity(id="na6", name="Quais de Loire", kind="outdoor", minutes=40, price_eur=0, tip="Promenade"),
            ],
        ),
        DayPlan(
            day=3,
            title="Jardins",
            walk_km=2.3,
            activities=[
                Activity(id="na7", name="Jardin des Plantes", kind="outdoor", minutes=70, price_eur=0, tip="Serres"),
                Activity(id="na8", name="Musée d’arts", kind="museum", minutes=80, price_eur=8, tip="Collections"),
                Activity(id="na9", name="Place Royale", kind="poi_free", minutes=25, price_eur=0, tip="Fontaine"),
            ],
        ),
    ],
    "bordeaux": [
        DayPlan(
            day=1,
            title="Miroir d’eau",
            walk_km=1.8,
            activities=[
                Activity(id="bo1", name="Place de la Bourse", kind="poi_free", minutes=40, price_eur=0, tip="Photo"),
                Activity(id="bo2", name="Miroir d’eau", kind="poi_free", minutes=30, price_eur=0, tip="Reflet"),
                Activity(id="bo3", name="Visite Grand Théâtre", kind="tour", minutes=45, price_eur=11, tip="Colonnes"),
            ],
        ),
        DayPlan(
            day=2,
            title="Chartrons",
            walk_km=2.5,
            activities=[
                Activity(id="bo4", name="Rue Notre-Dame", kind="poi_free", minutes=50, price_eur=0, tip="Antiquaires"),
                Activity(id="bo5", name="CAPC musée", kind="museum", minutes=80, price_eur=8, tip="Contemporain"),
                Activity(id="bo6", name="Quais des Chartrons", kind="outdoor", minutes=40, price_eur=0, tip="Balade"),
            ],
        ),
        DayPlan(
            day=3,
            title="Saint-Michel",
            walk_km=2.1,
            activities=[
                Activity(id="bo7", name="Basilique Saint-Michel", kind="poi_free", minutes=45, price_eur=0, tip="Flèche"),
                Activity(id="bo8", name="Dégustation marché Capucins", kind="tasting", minutes=60, price_eur=18, tip="Goûts"),
                Activity(id="bo9", name="Porte Cailhau", kind="poi_free", minutes=30, price_eur=0, tip="Rempart"),
            ],
        ),
        DayPlan(
            day=4,
            title="Rive droite",
            walk_km=3.0,
            activities=[
                Activity(id="bo10", name="Pont de pierre", kind="poi_free", minutes=25, price_eur=0, tip="Panorama"),
                Activity(id="bo11", name="Darwin écosystème", kind="poi_free", minutes=70, price_eur=0, tip="Lieu hybride"),
                Activity(id="bo12", name="Jardin botanique", kind="outdoor", minutes=55, price_eur=0, tip="Pause verte"),
            ],
        ),
        DayPlan(
            day=5,
            title="Cité du Vin",
            walk_km=2.4,
            activities=[
                Activity(id="bo13", name="Cité du Vin", kind="museum", minutes=120, price_eur=22, tip="Immersif"),
                Activity(id="bo14", name="Bassins à flot", kind="poi_free", minutes=45, price_eur=0, tip="Quartier"),
                Activity(id="bo15", name="Hangar 14", kind="poi_free", minutes=35, price_eur=0, tip="Fin"),
            ],
        ),
    ],
    "marseille": [
        DayPlan(
            day=1,
            title="Vieux-Port",
            walk_km=3.2,
            activities=[
                Activity(id="ma1", name="Vieux-Port", kind="poi_free", minutes=40, price_eur=0, tip="Cœur"),
                Activity(id="ma2", name="MuCEM", kind="museum", minutes=90, price_eur=11, tip="Musée & fort"),
                Activity(id="ma3", name="Notre-Dame de la Garde", kind="poi_free", minutes=70, price_eur=0, tip="Vue 360°"),
            ],
        ),
        DayPlan(
            day=2,
            title="Panier",
            walk_km=2.0,
            activities=[
                Activity(id="ma4", name="Le Panier", kind="poi_free", minutes=60, price_eur=0, tip="Rues"),
                Activity(id="ma5", name="Vieille Charité", kind="museum", minutes=50, price_eur=7, tip="Cour"),
                Activity(id="ma6", name="Cathédrale Major", kind="poi_free", minutes=40, price_eur=0, tip="Dômes"),
            ],
        ),
        DayPlan(
            day=3,
            title="Corniche",
            walk_km=2.7,
            activities=[
                Activity(id="ma7", name="Corniche Kennedy", kind="outdoor", minutes=55, price_eur=0, tip="Mer"),
                Activity(id="ma8", name="Vallon des Auffes", kind="poi_free", minutes=45, price_eur=0, tip="Petit port"),
                Activity(id="ma9", name="Croisière calanques (demi)", kind="tour", minutes=90, price_eur=29, tip="Option mer"),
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
