from flask import Blueprint, render_template, request, jsonify, send_file
from app import db
from models import Person, Schedule, Certificate
from datetime import datetime, timedelta
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment
import io

report_bp = Blueprint('report', __name__)

@report_bp.route('/attendance')
def attendance():
    """出勤统计报表"""
    start_date = request.args.get('start_date', 
                                 (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'))
    end_date = request.args.get('end_date', 
                               datetime.now().strftime('%Y-%m-%d'))
    
    start = datetime.strptime(start_date, '%Y-%m-%d').date()
    end = datetime.strptime(end_date, '%Y-%m-%d').date()
    
    # 统计每个人的出勤情况
    persons = Person.query.filter_by(status='在岗').all()
    attendance_data = []
    
    for person in persons:
        schedules = Schedule.query.filter(
            Schedule.person_id == person.id,
            Schedule.date >= start,
            Schedule.date <= end
        ).all()
        
        work_days = len([s for s in schedules if s.shift_type != '休息'])
        rest_days = len([s for s in schedules if s.shift_type == '休息'])
        
        attendance_data.append({
            'person': person,
            'work_days': work_days,
            'rest_days': rest_days,
            'total_days': work_days + rest_days
        })
    
    return render_template(
        'report/attendance.html',
        attendance_data=attendance_data,
        start_date=start_date,
        end_date=end_date
    )

@report_bp.route('/certificate-expiry')
def certificate_expiry():
    """证书到期提醒报表"""
    today = datetime.now().date()
    warning_date = today + timedelta(days=30)  # 30天内到期
    
    expiring_certs = Certificate.query.filter(
        Certificate.expiry_date <= warning_date,
        Certificate.expiry_date >= today,
        Certificate.is_valid == True
    ).all()
    
    expired_certs = Certificate.query.filter(
        Certificate.expiry_date < today,
        Certificate.is_valid == True
    ).all()
    
    return render_template(
        'report/certificate_expiry.html',
        expiring_certs=expiring_certs,
        expired_certs=expired_certs
    )

@report_bp.route('/schedule-export')
def schedule_export():
    """导出排班表（Excel）"""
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
    ).order_by(Schedule.date, Schedule.person_id).all()
    
    # 创建 Excel
    wb = Workbook()
    ws = wb.active
    ws.title = f'{year}年{month}月排班表'
    
    # 表头
    headers = ['日期', '姓名', '工号', '班次', '岗位', '备注']
    for col, header in enumerate(headers, 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = Font(bold=True)
        cell.alignment = Alignment(horizontal='center')
    
    # 数据
    for row, schedule in enumerate(schedules, 2):
        ws.cell(row=row, column=1, value=schedule.date.strftime('%Y-%m-%d'))
        ws.cell(row=row, column=2, value=schedule.person.name)
        ws.cell(row=row, column=3, value=schedule.person.employee_id)
        ws.cell(row=row, column=4, value=schedule.shift_type)
        ws.cell(row=row, column=5, value=schedule.position)
        ws.cell(row=row, column=6, value=schedule.notes)
    
    # 保存到内存
    excel_file = io.BytesIO()
    wb.save(excel_file)
    excel_file.seek(0)
    
    return send_file(
        excel_file,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=f'排班表_{year}年{month}月.xlsx'
    )

@report_bp.route('/workload')
def workload():
    """工作负荷分析"""
    persons = Person.query.filter_by(status='在岗').all()
    workload_data = []
    
    for person in persons:
        # 统计最近30天的排班
        start_date = datetime.now().date() - timedelta(days=30)
        schedules = Schedule.query.filter(
            Schedule.person_id == person.id,
            Schedule.date >= start_date
        ).all()
        
        day_shifts = len([s for s in schedules if s.shift_type == '白班'])
        night_shifts = len([s for s in schedules if s.shift_type == '夜班'])
        duty_shifts = len([s for s in schedules if s.shift_type == '值班'])
        
        workload_data.append({
            'person': person,
            'day_shifts': day_shifts,
            'night_shifts': night_shifts,
            'duty_shifts': duty_shifts,
            'total_shifts': day_shifts + night_shifts + duty_shifts
        })
    
    return render_template('report/workload.html', workload_data=workload_data)
