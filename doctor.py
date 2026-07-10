class Doctor :

    SPECIALIZATIONS = (
        "Cardiology",
        "Orthopedic",
        "Dermatology",
        "Neurology",
        "Pediatrics"
    )

    def __init__ ( self, doctor_id, name, specialization, fee, availability ) :
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.fee = fee
        self.availability = availability
    
    def display_details ( self ) :

        print ( "\n----- Doctor Details -----" )
        
        print ( "Doctor ID : ", self.doctor_id )
        print ( "Name : ", self.name )
        print ( "Specialization : ", self.specialization )
        print ( "Consultation Fee : ", self.fee )
        print ( "Availability : ", self.availability )
        print ( "=" * 35 )

