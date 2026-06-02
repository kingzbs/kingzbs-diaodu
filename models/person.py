from app import db
from datetime import datetime

class Person(db.Model):
    """人员模型"""
    __tablename__ = 'person'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    employee_id = db.Column(db.String(50), unique=True)
    position = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    email = db.Column(db.String(120))
    join_date = db.Column(db.Date)
    status = db.Column(db.String(20), default='在岗')
    created_at = db.Column(db.DateTime, default=datetime.now)
    
    # 关系
    certificates = db.relationship('Certificate', backref='person', lazy=True, cascade='all, delete-orphan')
    schedules = db.relationship('Schedule', backref='person', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Person {self.name}>'
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'name': self.name,
            'employee_id': self.employee_id,
            'position': self.position,
            'phone': self.phone,
            'email': self.email,
            'join_date': self.join_date.isoformat() if self.join_date else None,
            'status': self.status
        }
    
    def get_active_certificates(self):
        """获取有效证书"""
        return [c for c in self.certificates if c.is_valid and c.expiry_date > datetime.now().date()]
    
    def get_expiring_certificates(self, days=30):
        """获取即将到期的证书"""
        from datetime import timedelta
        warning_date = datetime.now().date() + timedelta(days=days)
        return [c for c in self.certificates 
                if c.is_valid and c.expiry_date <= warning_date and c.expiry_date >= datetime.now().date()]
