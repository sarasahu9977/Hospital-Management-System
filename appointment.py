class Appointment :

    def __init__ ( self, appointment_id, patient, doctor, date, time ) :
        self.appointment_id = appointment_id
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time
    
    def display_details ( self ) :

        print ( "\n----- Appointment Details -----" )
        
        print ( "Appointment ID : ", self.appointment_id )
        print ( "Patient : ", self.patient.name )
        print ( "Doctor : ", self.doctor.name )
        print ( "Date : ", self.date )
        print ( "Time : ", self.time )
        print ( "=" * 35 )