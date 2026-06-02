from app import db
from datetime import datetime

class Certificate(db.Model):
    """证书模型"""
    __tablename__ = 'certificate'
    
    id = db.Column(db.Integer, primary_key=True)
    person_id = db.Column(db.Integer, db.ForeignKey('person.id'), nullable=False)
    cert_type = db.Column(db.String(100))
    cert_number = db.Column(db.String(100))
    issue_date = db.Column(db.Date)
    expiry_date = db.Column(db.Date)
    is_valid = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.now)
    
    def __repr__(self):
        return f'<Certificate {self.cert_type}: {self.cert_number}>'
    
    def is_expired(self):
        """检查是否过期"""
        return datetime.now().date() > self.expiry_date
    
    def days_until_expiry(self):
        """距离到期还有多少天"""
        return (self.expiry_date - datetime.now().date()).days
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'person_id': self.person_id,
            'cert_type': self.cert_type,
            'cert_number': self.cert_number,
            'issue_date': self.issue_date.isoformat() if self.issue_date else None,
            'expiry_date': self.expiry_date.isoformat() if self.expiry_date else None,
            'is_valid': self.is_valid,
            'is_expired': self.is_expired(),
            'days_until_expiry': self.days_until_expiry()
        }
