from database.database import get_connection

conn = get_connection()
cursor = conn.cursor(buffered=True)

def get_doctor_details(doctor_name,doctor_password):
    sql="select * from doctor_details where doctor_name=%s and doctor_password=%s"
    val=(doctor_name,doctor_password)

    cursor.execute(sql,val)
    user=cursor.fetchall()

    return user

def add_department(doctor_department,doctor_name):
    sql = """UPDATE doctor_details SET doctor_department=%s WHERE doctor_name=%s """
    val = (doctor_department, doctor_name)

    cursor.execute(sql,val)
    conn.commit()

def get_patient(doctor_department):
    sql="select * from patient_details where doctor_department=%s "
    val=(doctor_department,)

    cursor.execute(sql,val)
    result=cursor.fetchall()
    return result