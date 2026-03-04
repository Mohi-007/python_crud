from datetime import date
from app.extensions import db

class Attendance(db.Model):
    __tablename__ = 'attendance'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.id'), nullable=False)
    date = db.Column(db.Date, default=date.today, nullable=False)
    status = db.Column(db.String(20), nullable=False) # 'Present', 'Absent'
    remarks = db.Column(db.String(255), nullable=True)

    def __repr__(self):
        return f'<Attendance {self.date} Student {self.student_id}: {self.status}>'
