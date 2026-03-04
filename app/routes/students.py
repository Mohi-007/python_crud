from flask import Blueprint, render_template, redirect, url_for, flash, request
from app.extensions import db
from app.models.student import Student
from app.forms import StudentForm

students_bp = Blueprint('students', __name__)

@students_bp.route('/', methods=['GET'])
def index():
    search = request.args.get('search', '')
    page = request.args.get('page', 1, type=int)
    
    query = Student.query
    if search:
        query = query.filter((Student.name.ilike(f'%{search}%')) | (Student.register_number.ilike(f'%{search}%')))
        
    pagination = query.order_by(Student.created_at.desc()).paginate(page=page, per_page=10, error_out=False)
    students = pagination.items
    
    return render_template('students.html', students=students, pagination=pagination, search=search)

@students_bp.route('/add', methods=['GET', 'POST'])
def add():
    form = StudentForm()
    if form.validate_on_submit():
        if Student.query.filter_by(register_number=form.register_number.data).first():
            flash('A student with this register number already exists.', 'error')
            return redirect(url_for('students.add'))
            
        if Student.query.filter_by(email=form.email.data).first():
            flash('A student with this email already exists.', 'error')
            return redirect(url_for('students.add'))

        student = Student(
            name=form.name.data,
            register_number=form.register_number.data,
            department=form.department.data,
            email=form.email.data,
            phone=form.phone.data
        )
        db.session.add(student)
        db.session.commit()
        flash('Student added successfully!', 'success')
        return redirect(url_for('students.index'))
    return render_template('student_form.html', form=form, title='Add Student')

@students_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    student = Student.query.get_or_404(id)
    form = StudentForm(obj=student)
    
    if form.validate_on_submit():
        existing_reg = Student.query.filter_by(register_number=form.register_number.data).first()
        if existing_reg and existing_reg.id != id:
            flash('Register number already in use by another student.', 'error')
            return render_template('student_form.html', form=form, title='Edit Student')
            
        student.name = form.name.data
        student.register_number = form.register_number.data
        student.department = form.department.data
        student.email = form.email.data
        student.phone = form.phone.data
        
        db.session.commit()
        flash('Student updated successfully!', 'success')
        return redirect(url_for('students.index'))
    return render_template('student_form.html', form=form, title='Edit Student', student=student)

@students_bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    flash('Student deleted successfully!', 'success')
    return redirect(url_for('students.index'))
