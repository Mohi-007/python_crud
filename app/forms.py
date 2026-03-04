from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, SelectField, DateField
from wtforms.validators import DataRequired, Email, Length

class StudentForm(FlaskForm):
    name = StringField('Full Name', validators=[DataRequired(), Length(max=100)])
    register_number = StringField('Register Number', validators=[DataRequired(), Length(max=50)])
    department = StringField('Department', validators=[DataRequired(), Length(max=100)])
    email = StringField('Email', validators=[DataRequired(), Email(), Length(max=120)])
    phone = StringField('Phone Number', validators=[DataRequired(), Length(max=20)])
    submit = SubmitField('Save Student')

class AttendanceForm(FlaskForm):
    date = DateField('Attendance Date', validators=[DataRequired()])
    status = SelectField('Status', choices=[('Present', 'Present'), ('Absent', 'Absent')], validators=[DataRequired()])
    remarks = StringField('Remarks (Optional)', validators=[Length(max=255)])
    submit = SubmitField('Mark Attendance')

class BulkAttendanceForm(FlaskForm):
    date = DateField('Attendance Date', validators=[DataRequired()])
    submit = SubmitField('Submit Bulk Attendance')
