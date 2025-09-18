STYLES = {
    "button_style": """
        QPushButton {
            background-color: #f0f0f0;
            border: 1px solid #cccccc;
            padding: 5px;
            border-radius: 3px;
        }
        QPushButton:hover {
            background-color: #ffff00;
            border: 1px solid #888800;
        }
        QPushButton:pressed {
            background-color: #cccc00;
        }
        QPushButton:disabled {
            background-color: #cccccc;
            color: #888888;
        }
    """,
    
    "window_style": """
        QMainWindow::title {
            color: blue;
            background-color: #f0f0f0;
            font-weight: bold;
            padding: 5px;
        }
        QMainWindow {
            background-color: #f0f0f0;
        }
    """
}