#Create a Python program to manage patient registration and consultation using Multithreading.

#Requirements:

#1. Create a class named Patient with:
#- Patient ID
#- Patient Name
#- Disease Name
#2. Create two threads:
#- Registration Thread
#- Consultation Thread
#3. Registration Thread should display patient details.

#4. Consultation Thread should display consultation status.

#5. Handle exceptions:
#- Patient ID should be numeric.
#- Patient Name should not be empty.
#- Disease Name should not be empty.
import threading
class Patient:
    def __init__(self,P_ID,P_name,D_name):
        self.P_ID = P_ID
        self.P_name = P_name
        self.D_name = D_name
    def Registration(self):
        print("Patient registration:")
        print("Enter the patient ID:",self.P_ID)
        print("Enter the patient name:",self.P_name)
        print("Enter the diseae name:",self.D_name)
    def consultation(self):
        print("Patient is ready for consultation:")

try:
    P_Id = input("enter the pid:")
    if not P_Id.isdigit():
        raise ValueError("patirnt id must be numeric")
    P_name = input("Enter the patient name:")
    if P_name == "":
        raise ValueError("enter the value:")
    D_name = input("Enter the diedease name:")
    if D_name == "":
        raise ValueError("should not be empty")
except ValueError as e:
    print("enter valid values",e)
P = Patient(P_Id,P_name,D_name)
P.Registration()
t1=threading.Thread(target=P.Registration)
t2=threading.Thread(target=P.consultation)
t1.start()
t2.start()
t1.join()
t2.join()
    

