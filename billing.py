class Billing :

    def __init__ ( self, bill_id, patient, doctor_fee, medicine_cost ) :
        self.bill_id = bill_id
        self.patient = patient
        self.doctor_fee = doctor_fee
        self.medicine_cost = medicine_cost

        self.total_bill = doctor_fee + medicine_cost

    def display_bill ( self ) :

        print ( "\n----- BILL -----" )

        print ( "Bill ID : ", self.bill_id )
        print ( "Patient : ", self.patient.name )
        print ( "Doctor Fee : ", self.doctor_fee )
        print ( "Medicine Cost : ", self.medicine_cost )
        print ( "-" * 40 )
        print ( "Total : ", self.total_bill )
        print ( "=" * 40 )