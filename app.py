from flask import Flask, render_template, url_for, request
from werkzeug.utils import redirect

from admin.admin_routes import admin_bp
from doctor.doctor_routes import doctor_bp
from admin.admin_db import add_doctor_details,view_doctor_details
from doctor.doctor_db import get_doctor_details,add_department
from patient.patient_db import add_patient_details,get_patient_details

app= Flask(__name__)
app.register_blueprint(admin_bp,url_prefix="/admin")
app.register_blueprint(doctor_bp,url_prefix="/doctor")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/admin")
def admin():
    return redirect(url_for("admin.dashboard"))

@app.route("/view_patients")
def view_patients():
    patient_details=get_patient_details()
    return render_template("admin/view_patient.html",patient_details=patient_details)

@app.route("/add_doctor",methods=["POST","GET"])
def add_doctor():
    if request.method=="POST":
        doctor_name=request.form.get("doctor_name")
        doctor_email=request.form.get("doctor_email")
        doctor_password=request.form.get("doctor_password")

        add_doctor_details(doctor_name,doctor_email,doctor_password)

        return render_template("admin/admin_dashboard.html")
    return render_template("admin/add_doctor.html")

@app.route("/view_doctors",methods=["POST","GET"])
def view_doctors():
    doctor_details=view_doctor_details()
    return render_template("admin/doctor.html",doctor_details=doctor_details)

@app.route("/doctor",methods=["POST","GET"])
def doctor():
    if request.method=="POST":
        doctor_name=request.form.get("doctor_name")
        doctor_department=request.form.get("doctor_department")
        doctor_password=request.form.get("doctor_password")

        doctor_details=get_doctor_details(doctor_name,doctor_password)
        add_department(doctor_department,doctor_name)

        return redirect(url_for("doctor.dashboard",doctor_department=doctor_department))


    return render_template("doctor/doctor_login.html")

@app.route("/patient",methods=["POST","GET"])
def patient():
    if request.method=="POST":
        patient_name=request.form.get("patient_name")
        patient_number=request.form.get("patient_number")
        doctor_department=request.form.get("doctor_department")

        add_patient_details(patient_name,patient_number,doctor_department)
        return "successfully patient data registered"

    return render_template("patient/patient_login.html")

if __name__=="__main__":
    app.run(debug=True)