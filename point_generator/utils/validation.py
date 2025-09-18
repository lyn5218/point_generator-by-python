import os
from typing import Tuple, Optional

class InputValidator:
    @staticmethod
    def validate_stl_path(stl_path: str) -> Tuple[bool, str]:
        """验证STL文件路径"""
        if not stl_path or not stl_path.strip():
            return False, "STL文件路径不能为空"
        
        if not os.path.isfile(stl_path):
            return False, "提供的文件路径无效或文件不存在"
        
        if not stl_path.lower().endswith('.stl'):
            return False, "文件必须是 .stl 格式"
        
        return True, "验证通过"
    
    @staticmethod
    def validate_point_count(point_count_str: str) -> Tuple[bool, str, Optional[int]]:
        """验证点数输入"""
        if not point_count_str or not point_count_str.strip():
            return False, "请输入有效的点数（正整数）", None
        
        if not point_count_str.isdigit():
            return False, "请输入有效的点数（正整数）", None
        
        point_count = int(point_count_str)
        if point_count <= 0:
            return False, "点数必须大于0", None
        
        return True, "验证通过", point_count
    
    @staticmethod
    def validate_all_inputs(stl_path: str, point_count_str: str) -> Tuple[bool, str, Optional[int]]:
        """验证所有输入"""
        # 验证STL路径
        stl_valid, stl_msg = InputValidator.validate_stl_path(stl_path)
        if not stl_valid:
            return False, stl_msg, None
        
        # 验证点数
        count_valid, count_msg, point_count = InputValidator.validate_point_count(point_count_str)
        if not count_valid:
            return False, count_msg, None
        
        return True, "所有输入验证通过", point_count