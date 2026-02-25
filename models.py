from dataclasses import dataclass, field
from datetime import datetime
import uuid
from typing import List, Optional

@dataclass
class Room:
    name: str
    length_ft: float
    width_ft: float
    height_ft: float = 10.0
    doors: int = 1
    windows: int = 1
    photo_path: Optional[str] = None
    id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: datetime = field(default_factory=datetime.now)

    @property
    def area_ft(self) -> float:
        return self.length_ft * self.width_ft

    @property
    def area_sq_m(self) -> float:
        return self.area_ft * 0.0929

    @property
    def volume_ft(self) -> float:
        return self.area_ft * self.height_ft

@dataclass
class Product:
    id: str
    name: str
    category: str
    price: float
    description: str
    icon: str  # Icon name or emoji
    rating: float = 4.5
    brand: str = "SpaceAI"
    color: str = "#607D8B"  # Hex color
    platform: Optional[str] = None
    external_url: Optional[str] = None

@dataclass
class CostItem:
    name: str
    category: str
    unit_price: float
    quantity: int = 1
    unit: str = "pcs"
    id: str = field(default_factory=lambda: str(uuid.uuid4()))

    @property
    def total(self) -> float:
        return self.unit_price * self.quantity

@dataclass
class LayoutRoom:
    label: str
    x: float
    y: float
    width: float
    height: float
    color: str

@dataclass
class HouseLayout:
    name: str
    land_length: float
    land_width: float
    rooms: List[LayoutRoom]
    floors: int = 1
    ai_score: float = 90.0
    daylight_rating: float = 4.5
    ai_suggestion: str = "Ideal for natural ventilation."
    efficiency_level: str = "A+"

    @property
    def total_area(self) -> float:
        return self.land_length * self.land_width

    @property
    def covered_area(self) -> float:
        return sum(r.width * r.height for r in self.rooms)

    @property
    def coverage_percent(self) -> float:
        if self.total_area > 0:
            return (self.covered_area / self.total_area) * 100
        return 0

@dataclass
class DesignSuggestion:
    title: str
    description: str
    color_palette: List[str]
    furniture_items: List[str]
    tips: List[str]
    recommended_product_ids: List[str] = field(default_factory=list)
