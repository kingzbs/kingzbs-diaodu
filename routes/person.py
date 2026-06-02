from flask import Blueprint, render_template, request, jsonify, flash, redirect, url_for
from app import db
from models import Person, Certificate
from datetime import datetime

person_bp = Blueprint('person', __name__)

@person_bp.route('/list')
def list_persons():
    """人员列表"""
    page = request.args.get('page', 1, type=int)
    persons = Person.query.paginate(page=page, per_page=20)
    return render_template('person/list.html', persons=persons)

@person_bp.route('/add', methods=['GET', 'POST'])
def add_person():
    """添加人员"""
    if request.method == 'POST':
        person = Person(
            name=request.form['name'],
            employee_id=request.form['employee_id'],
            position=request.form['position'],
            phone=request.form['phone'],
            email=request.form['email'],
            join_date=datetime.strptime(request.form['join_date'], '%Y-%m-%d')
        )
        db.session.add(person)
        db.session.commit()
        flash('人员添加成功')
        return redirect(url_for('person.list_persons'))
    
    return render_template('person/add.html')

@person_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_person(id):
    """编辑人员"""
    person = Person.query.get_or_404(id)
    
    if request.method == 'POST':
        person.name = request.form['name']
        person.employee_id = request.form['employee_id']
        person.position = request.form['position']
        person.phone = request.form['phone']
        person.email = request.form['email']
        person.status = request.form['status']
        
        db.session.commit()
        flash('人员信息已更新')
        return redirect(url_for('person.list_persons'))
    
    return render_template('person/edit.html', person=person)

@person_bp.route('/delete/<int:id>', methods=['POST'])
def delete_person(id):
    """删除人员"""
    person = Person.query.get_or_404(id)
    db.session.delete(person)
    db.session.commit()
    flash('人员已删除')
    return redirect(url_for('person.list_persons'))

@person_bp.route('/view/<int:id>')
def view_person(id):
    """查看人员详情"""
    person = Person.query.get_or_404(id)
    return render_template('person/view.html', person=person)

# 证书管理
@person_bp.route('/<int:person_id>/certificate/add', methods=['GET', 'POST'])
def add_certificate(person_id):
    """添加证书"""
    person = Person.query.get_or_404(person_id)
    
    if request.method == 'POST':
        cert = Certificate(
            person_id=person_id,
            cert_type=request.form['cert_type'],
            cert_number=request.form['cert_number'],
            issue_date=datetime.strptime(request.form['issue_date'], '%Y-%m-%d'),
            expiry_date=datetime.strptime(request.form['expiry_date'], '%Y-%m-%d')
        )
        db.session.add(cert)
        db.session.commit()
        flash('证书添加成功')
        return redirect(url_for('person.view_person', id=person_id))
    
    return render_template('person/add_certificate.html', person=person)
