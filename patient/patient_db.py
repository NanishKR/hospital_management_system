from database.database import get_connection

conn = get_connection()
cursor = conn.cursor(buffered=True)

def add_patient_details(patient_name,patient_number,doctor_department):
    if  patient_name!="" and patient_number!=""and doctor_department!="":
        sql="insert into patient_details(patient_name,patient_number,doctor_department) values(%s,%s,%s) "
        val=(patient_name,patient_number,doctor_department)

        cursor.execute(sql,val)
        conn.commit()

    return "invalid details"

def get_patient_details():
    sql="select * from patient_details"
    cursor.execute(sql)
    user=cursor.fetchall()

    return user