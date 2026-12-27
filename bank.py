#1. Create a function calculate_interest() in bankutils.py.
#2. Accept Principal Amount and Rate of Interest.
#3. Calculate simple interest using:
#\[
#SI = \frac{P \times R \times T}{100}
#\]

#4. Import bankutils.py into main.py.
#5. Display the calculated Simple Interest.
import bankutils
p = int(input("Enter the principle ammount:"))
R =int(input("Enter the rate of interest:"))
N = int(input("Enter number of years:"))
result = bankutils.calculate_insterest(p,R,N)
print(result)
