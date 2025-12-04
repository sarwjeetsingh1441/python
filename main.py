import sys
import mysql.connector
from tabulate import tabulate
from datetime import datetime

username="cliniccare"
Password="clinic@123"

# Establish the connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="computer"
)
cursor = conn.cursor()

# Ensure correct database is used
cursor.execute("CREATE DATABASE IF NOT EXISTS ClinicDB")
cursor.execute("USE ClinicDB")

# Create the table if it doesn't exist
cursor.execute("""
    CREATE TABLE IF NOT EXISTS MainTB(
        patient_no INT PRIMARY KEY,
        patient_name VARCHAR(40),
        gender VARCHAR(2),
        disease VARCHAR(20),
        phone_no VARCHAR(15),
        date DATE,
        time VARCHAR(10)
    )
""")

def register_and_book():
    cursor.execute("SELECT MAX(patient_no) FROM MainTB")
    max_patient_no = cursor.fetchone()[0]
    if max_patient_no is None:
        patient_no = 1
    else:
        patient_no = max_patient_no + 1
        
    patient_name = input("Enter patient name: ")
    gender = input("Enter gender: ")
    disease = input("Enter disease: ")
    phone_no = input("Enter phone number: ")
    
    while True:
        date = input("Enter appointment date (YYYY-MM-DD): ")
        if datetime.strptime(date, "%Y-%m-%d") >= datetime.now():
            break
        else:
            print("The appointment date cannot be before the current date. Please enter a valid date.")

    cursor.execute("SELECT MAX(time) FROM MainTB WHERE date = %s", (date,))
    max_time = cursor.fetchone()[0]
    if max_time is None:
        time = "08:00"
    else:
        time_hour, time_minute = map(int, max_time.split(":"))
        time_minute += 30
        if time_minute == 60:
            time_hour += 1
            time_minute = 0
        if time_hour < 17:
            time = f"{time_hour:02}:{time_minute:02}"
        else:
            print("No available slots for this date. Please choose another date.")
            return

    cursor.execute("INSERT INTO MainTB (patient_no, patient_name, gender, disease, phone_no, date, time)VALUES (%s, %s, %s, %s, %s, %s, %s)", 
                   (patient_no, patient_name, gender, disease, phone_no, date, time))
    conn.commit()
    
    print("\nPatient registered and appointment booked successfully!")
    print("\n--- Appointment Details ---")
    print(f"Patient ID: {patient_no}")
    print(f"Name: {patient_name}")
    print(f"Gender: {gender}")
    print(f"Disease: {disease}")
    print(f"Phone Number: {phone_no}")
    print(f"Date: {date}")
    print(f"Time: {time}")

def update_patient():
    patient_no = int(input("Enter patient number: "))
    column = input("Enter column to update (patient_name/gender/disease/phone_no): ")
    new_value = input(f"Enter new value for {column}: ")
    
    cursor.execute(f"UPDATE MainTB SET {column} = %s WHERE patient_no = %s", (new_value, patient_no))
    conn.commit()
    print("Patient details updated successfully!")

def view_patients():
    cursor.execute("SELECT * FROM MainTB")
    records = cursor.fetchall()
    print(tabulate(records, headers=["Patient No", "Name", "Gender", "Disease", "Phone No", "Date", "Time"], tablefmt="grid"))

def delete_patient():
    patient_no = int(input("Enter patient number to delete: "))
    cursor.execute("DELETE FROM MainTB WHERE patient_no = %s", (patient_no,))
    conn.commit()
    print("Patient record deleted successfully!")

def admin_section():
    while True:
        print("\nAdmin Section")
        print("1. View All Patients")
        print("2. Update Patient Details")
        print("3. Delete Patient Record")
        print("4. Exit Admin Section")
        choice = input("Enter your choice: ")

        if choice == '1':
            view_patients()
        elif choice == '2':
            update_patient()
        elif choice == '3':
            delete_patient()
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please try again.")

def patient_section():
    while True:
        print("\nPatient Section")
        print("1. Register and Book Appointment")
        print("2. Exit Patient Section")
        choice = input("Enter your choice: ")

        if choice == '1':
            register_and_book()
        elif choice == '2':
            break
        else:
            print("Invalid choice. Please try again.")

print("Welcome to the ClinicCare Management System")
while True:
    print("\nMain Menu")
    print("1. Admin Section")
    print("2. Patient Section")
    print("3. Exit")
    choice = int(input("Enter your choice: "))
    
    if choice == 1:
        user=input("Please enter username :")
        Pass=input("please Enter password :")
        if username==user and Password==Pass:
            admin_section()
        else:
            print("You have entered Invalid username or passoword")
    elif choice == 2:
        patient_section()
    elif choice == 3:
        print("Thanks You")
        sys.exit()
    else:
        print("You have entered an invalid value. Please try again.")

# Close the connection
conn.close()
