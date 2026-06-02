from flask import Blueprint, render_template, request, jsonify, flash, redirect, url_for
from app import db
from models import Person, Schedule
from datetime import datetime, timedelta
from utils.scheduler import generate_schedule

schedule_bp = Blueprint('schedule', __name__)

@schedule_bp.route('/calendar')
def calendar():
    """排班日历视图"""
    year = request.args.get('year', datetime.now().year, type=int)
    month = request.args.get('month', datetime.now().month, type=int)
    
    # 获取该月的所有排班
    start_date = datetime(year, month, 1).date()
    if month == 12:
        end_date = datetime(year+1, 1, 1).date() - timedelta(days=1)
    else:
        end_date = datetime(year, month+1, 1).date() - timedelta(days=1)
    
    schedules = Schedule.query.filter(
        Schedule.date >= start_date,
        Schedule.date <= end_date
    ).all()
    
    return render_template(
        'schedule/calendar.html',
        schedules=schedules,
        year=year,
        month=month
    )

@schedule_bp.route('/generate', methods=['GET', 'POST'])
def generate():
    """生成排班"""
    if request.method == 'POST':
        start_date = datetime.strptime(request.form['start_date'], '%Y-%m-%d').date()
        end_date = datetime.strptime(request.form['end_date'], '%Y-%m-%d').date()
        shift_type = request.form['shift_type']
        
        # 调用排班算法
        result = generate_schedule(start_date, end_date, shift_type)
        
        if result['success']:
            flash(f'成功生成 {result["count"]} 条排班记录')
            return redirect(url_for('schedule.calendar'))
        else:
            flash(f'排班生成失败: {result["error"]}')
    
    # 获取所有在岗人员
    persons = Person.query.filter_by(status='在岗').all()
    return render_template('schedule/generate.html', persons=persons)

@schedule_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_schedule(id):
    """编辑排班"""
    schedule = Schedule.query.get_or_404(id)
    
    if request.method == 'POST':
        schedule.shift_type = request.form['shift_type']
        schedule.position = request.form['position']
        schedule.notes = request.form['notes']
        db.session.commit()
        flash('排班已更新')
        return redirect(url_for('schedule.calendar'))
    
    return render_template('schedule/edit.html', schedule=schedule)

@schedule_bp.route('/delete/<int:id>', methods=['POST'])
def delete_schedule(id):
    """删除排班"""
    schedule = Schedule.query.get_or_404(id)
    db.session.delete(schedule)
    db.session.commit()
    flash('排班记录已删除')
    return redirect(url_for('schedule.calendar'))

@schedule_bp.route('/person/<int:person_id>')
def person_schedule(person_id):
    """查看个人排班"""
    person = Person.query.get_or_404(person_id)
    schedules = Schedule.query.filter_by(person_id=person_id).order_by(Schedule.date.desc()).all()
    return render_template('schedule/person.html', person=person, schedules=schedules)

@schedule_bp.route('/api/calendar-data')
def calendar_data():
    """API：获取日历数据（供前端AJAX调用）"""
    year = request.args.get('year', datetime.now().year, type=int)
    month = request.args.get('month', datetime.now().month, type=int)
    
    start_date = datetime(year, month, 1).date()
    if month == 12:
        end_date = datetime(year+1, 1, 1).date() - timedelta(days=1)
    else:
        end_date = datetime(year, month+1, 1).date() - timedelta(days=1)
    
    schedules = Schedule.query.filter(
        Schedule.date >= start_date,
        Schedule.date <= end_date
    ).all()
    
    data = []
    for s in schedules:
        data.append({
            'date': s.date.isoformat(),
            'person': s.person.name,
            'shift': s.shift_type,
            'position': s.position
        })
    
    return jsonify(data)
