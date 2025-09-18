from dataclasses import dataclass
from typing import List, Tuple
import numpy as np

@dataclass
class GenerationResult:
    points: List[np.ndarray]
    point_count: int
    processing_time: float
    mesh_info: dict
    
    def get_points_array(self) -> np.ndarray:
        """将点列表转换为numpy数组"""
        return np.array(self.points)