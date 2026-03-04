from flask import Blueprint, render_template, redirect, url_for, flash, request
from app.extensions import db
from app.models.student import Student
from app.models.attendance import Attendance
from app.forms import AttendanceForm, BulkAttendanceForm
from datetime import date, datetime

attendance_bp = Blueprint('attendance', __name__)

@attendance_bp.route('/', methods=['GET'])
def index():
    date_str = request.args.get('date', date.today().isoformat())
    selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    
    # Get all students
    students = Student.query.order_by(Student.register_number).all()
    
    # Get attendance for selected date
    attendance_records = Attendance.query.filter_by(date=selected_date).all()
    # Map student ID to their attendance record
    attendance_map = {record.student_id: record for record in attendance_records}
    
    bulk_form = BulkAttendanceForm(date=selected_date)
    
    return render_template('attendance.html', 
                           students=students, 
                           attendance_map=attendance_map, 
                           selected_date=selected_date,
                           bulk_form=bulk_form)

@attendance_bp.route('/mark/<int:student_id>', methods=['POST'])
def mark(student_id):
    student = Student.query.get_or_404(student_id)
    
    date_str = request.form.get('date', date.today().isoformat())
    status = request.form.get('status')
    
    if not status:
        flash('Status is required.', 'error')
        return redirect(url_for('attendance.index', date=date_str))
        
    selected_date = datetime.strptime(date_str, '%Y-%m-%d').date()
    
    # Check if record already exists
    record = Attendance.query.filter_by(student_id=student_id, date=selected_date).first()
    
    if record:
        record.status = status
    else:
        record = Attendance(student_id=student_id, date=selected_date, status=status)
        db.session.add(record)
        
    db.session.commit()
    flash(f'Attendance marked as {status} for {student.name}.', 'success')
    return redirect(url_for('attendance.index', date=date_str))

@attendance_bp.route('/bulk', methods=['POST'])
def bulk_mark():
    form = BulkAttendanceForm()
    if form.validate_on_submit():
        selected_date = form.date.data
        
        # Get all students
        students = Student.query.all()
        
        for student in students:
            # Check if record exists
            record = Attendance.query.filter_by(student_id=student.id, date=selected_date).first()
            if not record:
                # Default to Present if not marked
                new_record = Attendance(student_id=student.id, date=selected_date, status='Present')
                db.session.add(new_record)
                
        db.session.commit()
        flash(f'Bulk attendance initialized for {selected_date}.', 'success')
        return redirect(url_for('attendance.index', date=selected_date.isoformat()))
        
    flash('Invalid operation.', 'error')
    return redirect(url_for('attendance.index'))
