class Prescription : 

    def __init__ ( self, prescription_id, patient, doctor, medicine ) :
        self.prescription_id = prescription_id
        self.patient = patient
        self.doctor = doctor
        self.medicine = medicine
    
    def display_prescription ( self ) :

        print ( "\n" + "=" * 35 )
        print ( "\n      PRESCRIPTION     " )
        print ( "=" * 35 )

        print ( "Prescription ID : ", self.prescription_id )
        print ( "Patient : ", self.patient.name )
        print ( "Doctor : ", self.doctor.name )
        print ( "Disease : ", self.patient.disease )
        print ( "Medicine : ", self.medicine )

        print ( "=" * 35 )