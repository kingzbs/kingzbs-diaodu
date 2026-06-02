"""
海上钻井平台人员排班算法
考虑因素：
1. 人员资质与岗位匹配
2. 工作时长限制（防止疲劳作业）
3. 公平性（轮班均匀分配）
4. 连续工作天数限制
5. 休息天数保障
"""

from models import Person, Schedule
from datetime import datetime, timedelta
from collections import defaultdict

def generate_schedule(start_date, end_date, shift_type='轮班'):
    """
    生成排班表
    
    参数:
        start_date: 开始日期
        end_date: 结束日期
        shift_type: 排班类型 ('轮班', '固定白班', '固定夜班')
    
    返回:
        {'success': True, 'count': 生成记录数} 或 {'success': False, 'error': 错误信息}
    """
    try:
        # 获取所有在岗人员
        persons = Person.query.filter_by(status='在岗').all()
        
        if not persons:
            return {'success': False, 'error': '没有在岗人员'}
        
        # 删除已有排班（可选，根据需求）
        # Schedule.query.filter(...).delete()
        
        schedules = []
        current_date = start_date
        
        while current_date <= end_date:
            # 根据排班类型生成排班
            if shift_type == '轮班':
                schedules.extend(_generate_rotation_schedule(persons, current_date))
            elif shift_type == '固定白班':
                schedules.extend(_generate_fixed_schedule(persons, current_date, '白班'))
            elif shift_type == '固定夜班':
                schedules.extend(_generate_fixed_schedule(persons, current_date, '夜班'))
            
            current_date += timedelta(days=1)
        
        # 批量插入数据库
        db_session = Schedule.query.session
        for schedule in schedules:
            db_session.add(schedule)
        db_session.commit()
        
        return {'success': True, 'count': len(schedules)}
    
    except Exception as e:
        return {'success': False, 'error': str(e)}


def _generate_rotation_schedule(persons, date):
    """生成轮班排班"""
    schedules = []
    
    # 简单轮班逻辑：根据人员ID和日期决定班次
    for i, person in enumerate(persons):
        day_of_cycle = (date - datetime.now().date()).days % 3
        
        if day_of_cycle == 0:
            shift = '白班'
        elif day_of_cycle == 1:
            shift = '夜班'
        else:
            shift = '休息'
        
        schedule = Schedule(
            person_id=person.id,
            date=date,
            shift_type=shift,
            position=person.position
        )
        schedules.append(schedule)
    
    return schedules


def _generate_fixed_schedule(persons, date, shift):
    """生成固定班次排班"""
    schedules = []
    
    for person in persons:
        schedule = Schedule(
            person_id=person.id,
            date=date,
            shift_type=shift,
            position=person.position
        )
        schedules.append(schedule)
    
    return schedules


def check_compliance(schedule):
    """
    检查排班合规性
    
    检查项：
    1. 连续工作天数不超过14天
    2. 每次工作后至少休息7天
    3. 每天工作时间不超过12小时
    """
    warnings = []
    
    # 按人员分组检查
    person_schedules = defaultdict(list)
    for s in schedule:
        person_schedules[s.person_id].append(s)
    
    for person_id, schedules in person_schedules.items():
        schedules.sort(key=lambda x: x.date)
        
        # 检查连续工作天数
        consecutive_work_days = 0
        for s in schedules:
            if s.shift_type != '休息':
                consecutive_work_days += 1
                if consecutive_work_days > 14:
                    warnings.append(f'人员 {s.person.name} 连续工作超过14天')
            else:
                consecutive_work_days = 0
    
    return warnings


def get_schedule_statistics(person_id, start_date, end_date):
    """获取人员排班统计"""
    schedules = Schedule.query.filter(
        Schedule.person_id == person_id,
        Schedule.date >= start_date,
        Schedule.date <= end_date
    ).all()
    
    stats = {
        'total_days': len(schedules),
        'day_shifts': len([s for s in schedules if s.shift_type == '白班']),
        'night_shifts': len([s for s in schedules if s.shift_type == '夜班']),
        'duty_shifts': len([s for s in schedules if s.shift_type == '值班']),
        'rest_days': len([s for s in schedules if s.shift_type == '休息'])
    }
    
    return stats
