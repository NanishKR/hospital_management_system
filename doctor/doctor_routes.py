from flask import Blueprint, render_template, request,flash

from doctor.doctor_db import get_patient

doctor_bp = Blueprint("doctor", __name__)

@doctor_bp.route("/doctor_dashboard")
def dashboard():
    doctor_department = request.args.get("doctor_department")
    patient_details=get_patient(doctor_department)
    return render_template("doctor/doctor_dashboard.html",patient_details=patient_details)

