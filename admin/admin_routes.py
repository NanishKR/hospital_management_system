from flask import Flask,Blueprint,redirect,render_template

admin_bp=Blueprint("admin",__name__)

@admin_bp.route("/")
def dashboard():
    return render_template("admin/admin_dashboard.html")