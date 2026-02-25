import numpy as np
from sklearn.linear_model import LinearRegression
import random
from typing import Dict, List

class SpaceAIEngine:
    def __init__(self):
        # Mock ML Model for Cost Prediction
        # Features: [Area, Complexity(1-5), Style_Score(1-5)]
        self.cost_model = LinearRegression()
        
        # Training data: [Area, Complexity, Style] -> Price
        X = np.array([
            [100, 1, 1], [200, 2, 2], [300, 3, 3], [500, 4, 4], [1000, 5, 5],
            [150, 1, 2], [250, 2, 3], [400, 3, 4], [600, 5, 5], [120, 1, 1]
        ])
        y = np.array([
            25000, 60000, 110000, 250000, 600000,
            40000, 85000, 180000, 350000, 30000
        ])
        self.cost_model.fit(X, y)

    def predict_cost(self, area: float, complexity: int, style: str) -> float:
        style_map = {"Modern": 3, "Industrial": 4, "Biophilic": 5, "Minimalist": 2, "Scandinavian": 3}
        style_score = style_map.get(style, 3)
        prediction = self.cost_model.predict([[area, complexity, style_score]])
        return max(0, float(prediction[0]))

    def analyze_room_style_vibe(self, img_data) -> Dict:
        """Simulates an Image Classification ML Model (CNN)"""
        styles = ["Modern", "Industrial", "Biophilic", "Minimalist", "Scandinavian"]
        dominant_style = random.choice(styles)
        confidence = round(random.uniform(0.85, 0.99), 2)
        
        return {
            "style": dominant_style,
            "confidence": confidence,
            "recommendation": f"Your space has a strong {dominant_style} vibe. We recommend adding metallic accents to enhance it."
        }

    def generate_layout_logic(self, length: float, width: float) -> List[Dict]:
        """AI Layout Generator using procedural logic"""
        area = length * width
        rooms = []
        
        if area > 1000:
            rooms = [
                {"label": "Living Room", "size": area * 0.4},
                {"label": "Kitchen", "size": area * 0.15},
                {"label": "Bedroom 1", "size": area * 0.2},
                {"label": "Bedroom 2", "size": area * 0.15},
                {"label": "Bath", "size": area * 0.1}
            ]
        else:
            rooms = [
                {"label": "Studio Space", "size": area * 0.6},
                {"label": "Kitchenette", "size": area * 0.2},
                {"label": "Bath", "size": area * 0.2}
            ]
        return rooms
