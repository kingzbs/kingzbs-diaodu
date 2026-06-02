from app import db
from datetime import datetime

class Schedule(db.Model):
    """排班模型"""
    __tablename__ = 'schedule'
    
    id = db.Column(db.Integer, primary_key=True)
    person_id = db.Column(db.Integer, db.ForeignKey('person.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    shift_type = db.Column(db.String(20))  # 白班/夜班/值班/休息
    position = db.Column(db.String(100))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.now)
    
    __table_args__ = (
        db.UniqueConstraint('person_id', 'date', name='unique_person_date'),
    )
    
    def __repr__(self):
        return f'<Schedule {self.person.name} - {self.date}>'
    
    def to_dict(self):
        """转换为字典"""
        return {
            'id': self.id,
            'person_id': self.person_id,
            'person_name': self.person.name if self.person else None,
            'date': self.date.isoformat(),
            'shift_type': self.shift_type,
            'position': self.position,
            'notes': self.notes
        }
    
    @staticmethod
    def get_person_schedule(person_id, start_date, end_date):
        """获取某人在指定日期范围内的排班"""
        return Schedule.query.filter(
            Schedule.person_id == person_id,
            Schedule.date >= start_date,
            Schedule.date <= end_date
        ).order_by(Schedule.date).all()
    
    @staticmethod
    def get_date_schedule(date):
        """获取某天的所有排班"""
        return Schedule.query.filter(Schedule.date == date).all()
    
    @staticmethod
    def check_compliance(person_id, date, shift_type):
        """检查排班合规性"""
        from datetime import timedelta
        
        # 检查前一天是否休息
        prev_date = date - timedelta(days=1)
        prev_schedule = Schedule.query.filter_by(
            person_id=person_id,
            date=prev_date
        ).first()
        
        # 如果前一天是休息，今天可以工作
        # 如果前一天工作，需要检查连续工作天数
        if prev_schedule and prev_schedule.shift_type != '休息':
            # 统计连续工作天数
            consecutive_days = 1
            check_date = prev_date
            
            while True:
                check_date -= timedelta(days=1)
                sched = Schedule.query.filter_by(
                    person_id=person_id,
                    date=check_date
                ).first()
                
                if sched and sched.shift_type != '休息':
                    consecutive_days += 1
                else:
                    break
            
            # 检查是否超过最大连续工作天数
            if consecutive_days >= 14:
                return False, '连续工作天数超过14天'
        
        return True, '合规'
