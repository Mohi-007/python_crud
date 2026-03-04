from flask import Blueprint, render_template
from app.models.student import Student
from app.models.attendance import Attendance
from sqlalchemy import func
from datetime import date

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def dashboard():
    total_students = Student.query.count()
    
    # Today's attendance
    today = date.today()
    todays_attendance = Attendance.query.filter_by(date=today).count()
    todays_present = Attendance.query.filter_by(date=today, status='Present').count()
    
    attendance_percentage = 0
    if todays_attendance > 0:
        attendance_percentage = round((todays_present / todays_attendance) * 100)
    elif total_students > 0:
        # If no attendance marked today yet, base it on total students that could be present
        attendance_percentage = "N/A"

    return render_template('index.html', 
                           total_students=total_students,
                           todays_present=todays_present,
                           attendance_percentage=attendance_percentage,
                           today=today)
