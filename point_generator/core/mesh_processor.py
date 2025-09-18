import trimesh
import numpy as np
from typing import Tuple

class MeshProcessor:
    def __init__(self):
        self._ray_intersector = None
    
    def load_mesh(self, file_path: str) -> trimesh.Trimesh:
        """加载STL文件并返回三角形网格"""
        try:
            mesh = trimesh.load(file_path)
            return mesh
        except Exception as e:
            raise ValueError(f"无法加载STL文件: {e}")
    
    def is_point_inside_mesh(self, mesh: trimesh.Trimesh, point: np.ndarray) -> bool:
        """判断点是否在网格内（使用包围盒加速的射线法）"""
        # 1. 快速预检查：点是否在网格的轴向包围盒（AABB）内
        if not mesh.bounds[0][0] <= point[0] <= mesh.bounds[1][0] or \
           not mesh.bounds[0][1] <= point[1] <= mesh.bounds[1][1] or \
           not mesh.bounds[0][2] <= point[2] <= mesh.bounds[1][2]:
            return False

        # 2. 创建射线（沿X轴正方向）
        ray_direction = [1.0, 0.0, 0.0]
        ray_origin = point

        # 3. 获取或创建射线求交器
        if self._ray_intersector is None:
            self._ray_intersector = mesh.ray

        # 4. 计算射线与网格的交点
        locations, index_ray, index_tri = self._ray_intersector.intersects_location(
            ray_origins=[ray_origin],
            ray_directions=[ray_direction]
        )

        # 5. 根据交点数量的奇偶性判断
        return len(locations) % 2 == 1
    
    def get_mesh_info(self, mesh: trimesh.Trimesh) -> dict:
        """获取网格信息"""
        return {
            'bounds': mesh.bounds,
            'volume': mesh.volume,
            'area': mesh.area,
            'vertices_count': len(mesh.vertices),
            'faces_count': len(mesh.faces)
        }