from app import db
from models.person import Person, Certificate
from models.schedule import Schedule

# 导出所有模型
__all__ = ['db', 'Person', 'Certificate', 'Schedule']
