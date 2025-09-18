import numpy as np
import time
from typing import List
from models.data_models import GenerationResult

class PointGenerator:
    def __init__(self, mesh_processor):
        self.mesh_processor = mesh_processor
    
    def generate_random_point(self, mesh) -> np.ndarray:
        """在网格的边界框内生成一个随机点，并确认其在网格内部"""
        bbox_min = mesh.bounds[0]
        bbox_max = mesh.bounds[1]
        
        while True:
            random_point = np.random.uniform(bbox_min, bbox_max)
            if self.mesh_processor.is_point_inside_mesh(mesh, random_point):
                return random_point
    
    def generate_points(self, mesh, point_count: int) -> GenerationResult:
        """生成指定数量的随机点"""
        start_time = time.time()
        points = []
        
        for i in range(point_count):
            point = self.generate_random_point(mesh)
            points.append(point)
        
        end_time = time.time()
        processing_time = end_time - start_time
        
        mesh_info = self.mesh_processor.get_mesh_info(mesh)
        
        return GenerationResult(
            points=points,
            point_count=point_count,
            processing_time=processing_time,
            mesh_info=mesh_info
        )