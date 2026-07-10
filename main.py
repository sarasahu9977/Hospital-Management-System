from patient import Patient
from doctor import Doctor
from appointment import Appointment
from billing import Billing
from prescription import Prescription


from data import (
    patients,
    doctors,
    appointments,
    bills,
    prescriptions,
    medicine_dict
)


def menu ( ) :
    print ( "\n" + "=" * 45 )
    print ( "Hospital Management System" )
    print ( "=" * 45 )

    print ( "1. Register Patient" )
    print ( "2. Search Patient" )
    print ( "3. Register Doctor" )
    print ( "4. Search Doctor" )
    print ( "5. Book Appointment" )
    print ( "6. Cancel Appointment" )
    print ( "7. View Appointments" )
    print ( "8. Generate Bill" )
    print ( "9. Generate Prescription" )
    print ( "10. Appointment History" )
    print ( "11. Daily Patient Report" )
    print ( "12. Doctor-wise Schedule" )
    print ( "13. Exit" )


def register_patient ( ) :
    patient_id = input ( "Enter Patient ID : " )

    if patient_id in patients :
        print ( "Patients ID already exists !" )
        return 
    
    name = input ( "Enter Name : " )
    while True :
        try :
            age = int ( input ( "Enter Age : " ) )
            if age < 0 :
                print ( "Age cannot be negative !" )
                continue
            break
        except ValueError :
            print ( "Please enter numbers only." )

    gender = input ( "Enter Gender : " )
    disease = input ( "Enter Disease : " )

    patient = Patient ( 
        patient_id, 
        name, 
        age, 
        gender, 
        disease 
    )

    patients [ patient.patient_id ] = patient

    print ( "\nPatient Registered Successfully !" )
    patient.display_details ( )

    print ( "Total Patients : ", len ( patients ) )


def search_patient ( ) :
    patient_id = input ( "Enter Patient ID : " )

    if patient_id in patients :
        patient = patients [ patient_id ]
        patient.display_details ( )
    else :
        print ( "Patient Not Found !" )


def register_doctor ( ) :
    doctor_id = input ( "Enter Doctor ID : " )

    if doctor_id in doctors :
        print ( "Doctor ID already exists !" )
        return
    
    name = input ( "Enter Doctor Name : " )
    
    print ( "\nAvailable Specializations" )
    for specialization in Doctor.SPECIALIZATIONS :
        print ( "-",specialization )

    specialization = input ( "Enter Specialization : " )

    while True :
        try :
            fee = int ( input ( "Enter Consultation Fee : " ) )
            if fee < 0 :
                print ( "Fee cannot be negative." )
                continue
            break
        except ValueError :
            print ( "Invalid Input !" )
            
    availability = input ( "Available ( Yes/No ) : " )

    doctor = Doctor ( 
        doctor_id, 
        name, 
        specialization, 
        fee,
        availability
    )

    doctors [ doctor.doctor_id ] = doctor

    print ( "\nDoctor Registered Successfully !" )
    doctor.display_details ( )

    print ( "Total Doctors : ", len ( doctors ) )


def search_doctor ( ) :
        doctor_id = input ( "Enter Doctor ID : " )
        if doctor_id in doctors :
            doctor = doctors [ doctor_id ]
            doctor.display_details ( )
        else :
            print ( "Doctor Not Found !" )
            return 


def book_appointment ( ) :
    appointment_id = input ( "Enter Appointment ID : " )
    patient_id = input ( "Enter Patient ID : " )
    if patient_id not in patients :
        print ( "Patient Not Found !" )
        return
    doctor_id = input ( "Enter Doctor ID : " )
    if doctor_id not in doctors :
        print ( "Doctor Not Found !" )
        return
    date = input ( "Enter Date : " )
    time = input ( "Enter Time : " )
    patient = patients [ patient_id ]
    doctor = doctors [ doctor_id ]

    # Check doctor availability
    for appointment in appointments :
        if (
            appointment.doctor.doctor_id == doctor_id
            and appointment.date == date
            and appointment.time == time
        ) :
            print ( "Doctor is not available at this time !" )
            return
    appointment = Appointment (
        appointment_id,
        patient,
        doctor,
        date,
        time
    )
    appointments.append ( appointment )
    print ( "\nAppointment Booked Successfully !" )
    appointment.display_details (  )


def cancel_appointment ( ) :
    appointment_id = input ( "Enter Appointment ID : " )
    found = False
    for appointment in appointments :
        if appointment.appointment_id == appointment_id : 
            appointments.remove ( appointment )
            print ( "\nAppointment Cancelled Successfully !" )
            found = True
            break 
    if not found : 
        print ( "Appointment Not Found !" )


def view_appointments ( ) :
    if len ( appointments ) == 0 :
        print ( "No Appointments Found !" )
        return
    print ( "\n----- All Appointments -----" )
    for appointment in appointments :
        appointment.display_details ( )


def generate_bill ( ) :
    bill_id = input ( "Enter Bill ID : " )
    patient_id = input ( "Enter Patient ID : " )
    if patient_id not in patients : 
        print ( "Patient Not Found !" )
        return
    patient = patients [ patient_id ]
    doctor_fee = None
    for appointment in appointments :
        if appointment.patient.patient_id == patient_id :
            doctor_fee = appointment.doctor.fee
            break
    if doctor_fee is None :
        print ( "No Appointment Found For This Patient !" )
        return
    medicine_cost = int ( input ( "Enter Medicine Cost : " ) )
    bill = Billing (
        bill_id,
        patient,
        doctor_fee,
        medicine_cost
    )
    bills.append ( bill )
    print ( "\nBill Generated Successfully !" )
    bill.display_bill ( )


def generate_prescription ( ) :
    prescription_id = input ( "Enter Prescription ID : " )
    patient_id = input ( "Enter Patient ID : " )
    if patient_id not in patients :
        print ( "Patient Not Found !")
        return
    patient = patients [ patient_id ]
    doctor = None
    for appointment in appointments :
        if appointment.patient.patient_id == patient_id :
            doctor = appointment.doctor
            break
    if doctor is None :
        print ( "No Appointment Found!" )
        return
    medicine = medicine_dict.get ( 
        patient.disease, 
        "Consult Doctor" 
    )
    prescription = Prescription ( 
        prescription_id, 
        patient, 
        doctor, 
        medicine 
    )
    prescriptions.append ( prescription )
    print ( "\nPrescription Generated Successfully !" )
    prescription.display_prescription ( )


def appointment_history ( ) :
    patient_id = input ( "Enter Patient ID : " )
    if patient_id not in patients :
        print ( "Patient Not Found !" )
        return
    found = False
    print ( "\n----- Appointment History -----" )
    for appointment in appointments :
        if appointment.patient.patient_id == patient_id :
            appointment.display_details ( )
            found = True
    if not found :
        print ( "No Appointment History Found !" )


def daily_patient_report ( ) :
    date = input ( "Enter Date ( DD-MM-YYYY ) : " )
    count = 0
    print ( "\n----- Daily Patient Report -----" )
    for appointment in appointments :
        if appointment.date == date :
            print ( "Patient : ", appointment.patient.name )
            print ( "Doctor : ", appointment.doctor.name )
            print ( "Time : ", appointment.time )
            print ( "-" * 35 )
            count += 1
    if count == 0 :
        print ( "No Patients Found !" )
    else :
        print ( "Total Patients : ", count )


def doctor_schedule ( ) :
    doctor_id = input ( "Enter Doctor ID : " )
    if doctor_id not in doctors :
        print ( "Doctor Not Found !" )
        return
    doctor = doctors [ doctor_id ]
    count = 0
    print ( "\n----- Doctor Schedule -----")
    print ( "Doctor : ", doctor.name )
    print ( "-" * 35 )

    for appointment in appointments : 
        if appointment.doctor.doctor_id == doctor_id :
            print ( "Patient : ", appointment.patient.name )
            print ( "Date : ", appointment.date )
            print ( "Time : ", appointment.time )
            print ( "-" * 35 )
            count += 1
    if count == 0 :
        print ( "No Appointment Found !" )
    else :
        print ( "Total Appointments : ", count )


while True :
    menu ( )
    choice = input ( "Enter your choice : " )

    if choice == "1" :
        register_patient ( )

    elif choice == "2" :
        search_patient ( )

    elif choice == "3" :
        register_doctor ( )

    elif choice == "4" :
        search_doctor ( )

    elif choice == "5" :
        book_appointment ( )
        
    elif choice == "6" :
        cancel_appointment ( )
    
    elif choice == "7" :
        view_appointments ( )
    
    elif choice == "8" :
        generate_bill ( )

    elif choice == "9" :
        generate_prescription ( )

    elif choice == "10" :
        appointment_history ( )

    elif choice == "11" :
        daily_patient_report ( )

    elif choice == "12" :
        doctor_schedule ( )

    elif choice == "13" :
        print ( "Thank You !!!")
        break

    else :
        print ( "Invalid Choice" )


