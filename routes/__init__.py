# routes 包初始化文件
# 这个文件告诉Python这是一个包

# 可以在这里导入蓝图，方便外部导入
from routes.person import person_bp
from routes.schedule import schedule_bp
from routes.report import report_bp

__all__ = ['person_bp', 'schedule_bp', 'report_bp']
