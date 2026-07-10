class Patient :

    def __init__ ( self, patient_id, name, age, gender, disease ) :
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.disease = disease

    def display_details ( self ) :

        print ( "\n----- Patient Details -----" )
        
        print ( "Patient ID : ", self.patient_id )
        print ( "Name : ", self.name )
        print ( "Age : ", self.age )
        print ( "Gender : ", self.gender )
        print ( "Disease : ", self.disease )
        print ( "=" * 35 )
