import os
import numpy as np
import pandas as pd
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import (QMainWindow, QFileDialog, QMessageBox, 
                             QVBoxLayout, QHBoxLayout, QWidget, 
                             QLabel, QLineEdit, QPushButton, QTextEdit)
from PyQt5.QtCore import Qt

from gui.styles import STYLES
from utils.validation import InputValidator
from core.mesh_processor import MeshProcessor
from core.point_generator import PointGenerator

class PointGeneratorApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.points = []
        self.mesh_processor = MeshProcessor()
        self.point_generator = PointGenerator(self.mesh_processor)
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle("CFD Point Generator")
        self.setGeometry(100, 100, 800, 600)
        
        # 设置窗口图标
        try:
            icon_path = r"C:\Users\Lenovo\Desktop\2025-09-12_163827.png"
            if os.path.exists(icon_path):
                self.setWindowIcon(QIcon(icon_path))
        except Exception as e:
            print(f"设置图标失败: {e}")

        # 设置样式
        self.setStyleSheet(STYLES["window_style"])
        
        # 创建主部件和布局
        main_widget = QWidget()
        main_layout = QVBoxLayout()
        
        # 创建输入区域
        input_layout = self._create_input_layout()
        main_layout.addLayout(input_layout)
        
        # 创建结果显示区域
        result_layout = self._create_result_layout()
        main_layout.addLayout(result_layout)
        
        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)
    
    def _create_input_layout(self) -> QHBoxLayout:
        """创建输入区域布局"""
        input_layout = QHBoxLayout()
        
        # STL文件选择
        stl_layout = self._create_stl_input()
        input_layout.addLayout(stl_layout)
        
        # 点数输入
        points_layout = self._create_points_input()
        input_layout.addLayout(points_layout)
        
        # 保存选项
        save_layout = self._create_save_input()
        input_layout.addLayout(save_layout)
        
        return input_layout
    
    def _create_stl_input(self) -> QVBoxLayout:
        """创建STL文件输入布局"""
        stl_layout = QVBoxLayout()
        stl_layout.addWidget(QLabel("STL文件路径:"))
        
        self.stl_path_edit = QLineEdit()
        stl_layout.addWidget(self.stl_path_edit)
        
        self.browse_btn = QPushButton("浏览STL文件")
        self.browse_btn.clicked.connect(self.browse_stl)
        self.browse_btn.setStyleSheet(STYLES["button_style"])
        stl_layout.addWidget(self.browse_btn)
        
        return stl_layout
    
    def _create_points_input(self) -> QVBoxLayout:
        """创建点数输入布局"""
        points_layout = QVBoxLayout()
        points_layout.addWidget(QLabel("生成点数:"))
        
        self.point_count_edit = QLineEdit()
        self.point_count_edit.setPlaceholderText("请输入正整数")
        points_layout.addWidget(self.point_count_edit)
        
        self.generate_btn = QPushButton("生成随机点")
        self.generate_btn.setStyleSheet(STYLES["button_style"])
        self.generate_btn.clicked.connect(self.generate_points)
        points_layout.addWidget(self.generate_btn)
        
        return points_layout
    
    def _create_save_input(self) -> QVBoxLayout:
        """创建保存选项布局"""
        save_layout = QVBoxLayout()
        save_layout.addWidget(QLabel("保存选项:"))
        
        self.save_btn = QPushButton("另存为CSV")
        self.save_btn.clicked.connect(self.save_to_csv)
        self.save_btn.setStyleSheet(STYLES["button_style"])
        self.save_btn.setEnabled(False)
        save_layout.addWidget(self.save_btn)
        
        return save_layout
    
    def _create_result_layout(self) -> QVBoxLayout:
        """创建结果显示布局"""
        result_layout = QVBoxLayout()
        result_layout.addWidget(QLabel("生成的随机点:"))
        
        self.points_text = QTextEdit()
        self.points_text.setReadOnly(True)
        self.points_text.setPlaceholderText("生成的随机点将显示在这里...")
        result_layout.addWidget(self.points_text)
        
        return result_layout
    
    def browse_stl(self):
        """浏览选择STL文件"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择STL文件", "", "STL文件 (*.stl)"
        )
        if file_path:
            self.stl_path_edit.setText(file_path)
    
    def generate_points(self):
        """生成随机点的主函数"""
        stl_path = self.stl_path_edit.text().strip()
        point_count_str = self.point_count_edit.text().strip()
        
        # 验证输入
        is_valid, message, point_count = InputValidator.validate_all_inputs(stl_path, point_count_str)
        if not is_valid:
            QMessageBox.warning(self, "输入错误", message)
            return
        
        try:
            # 加载网格
            mesh = self.mesh_processor.load_mesh(stl_path)
            
            # 生成点
            result = self.point_generator.generate_points(mesh, point_count)
            self.points = result.points
            
            # 显示结果
            self.display_points(result)
            
            # 启用保存按钮
            self.save_btn.setEnabled(True)
            
            # 显示成功消息
            self.show_success_message(result)
            
        except Exception as e:
            QMessageBox.critical(self, "错误", f"处理过程中发生错误:\n{str(e)}")
    
    def display_points(self, result):
        """在文本框中显示生成的随机点"""
        if not result.points:
            self.points_text.setPlainText("没有生成任何点")
            return
        
        text = f"共生成 {result.point_count} 个随机点:\n\n"
        text += f"网格信息: 体积={result.mesh_info['volume']:.4f}, "
        text += f"面积={result.mesh_info['area']:.4f}, "
        text += f"顶点数={result.mesh_info['vertices_count']}, "
        text += f"面数={result.mesh_info['faces_count']}\n\n"
        
        for i, point in enumerate(result.points, 1):
            text += f"点 {i}: X={point[0]:.6f}, Y={point[1]:.6f}, Z={point[2]:.6f}\n"
        
        self.points_text.setPlainText(text)
    
    def show_success_message(self, result):
        """显示成功消息"""
        QMessageBox.information(
            self, 
            "完成", 
            f"成功生成 {result.point_count} 个随机点！\n"
            f"总耗时: {result.processing_time:.2f} 秒\n"
            f"平均每个点耗时: {result.processing_time/result.point_count:.4f} 秒\n\n"
            f"点数据已显示在文本框中，可以另存为CSV文件。"
        )
    
    def save_to_csv(self):
        """另存为CSV文件"""
        if not self.points:
            QMessageBox.warning(self, "保存错误", "没有可保存的数据")
            return
        
        file_path, _ = QFileDialog.getSaveFileName(
            self, "保存CSV文件", "", "CSV文件 (*.csv)"
        )
        
        if file_path:
            try:
                df = pd.DataFrame(self.points, columns=['X', 'Y', 'Z'])
                df.to_csv(file_path, index=False, float_format='%.6f')
                QMessageBox.information(self, "保存成功", f"文件已保存至:\n{file_path}")
            except Exception as e:
                QMessageBox.critical(self, "保存错误", f"保存文件时发生错误:\n{str(e)}")