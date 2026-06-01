from database.database import get_connection
conn = get_connection()
cursor = conn.cursor(buffered=True)

def add_doctor_details(doctor_name,doctor_email,doctor_password):
    if doctor_name!="" and doctor_email!=""and doctor_password!="":
        sql="insert into doctor_details(doctor_name,doctor_email,doctor_password) values(%s,%s,%s) "
        val=(doctor_name,doctor_email,doctor_password)

        cursor.execute(sql,val)
        conn.commit()

    return "invalid details"

def view_doctor_details():
    sql="select * from doctor_details "
    cursor.execute(sql)
    user=cursor.fetchall()

    return user
