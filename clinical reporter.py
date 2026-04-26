a = input("enter your name:")
b = int(input("age:"))
c = input("gender:")
d = int(input("temperature:"))
f = input("headache(yes or no):").lower()
if f == "yes":
    headache_level = input ("headache level (low/med/high):")
else:
        headache_level = "none"
e = input("fever(yes or no):").lower()
if e == "yes":
    days = int(input ("how many days?:"))
else:
        days = 0
print("---PATIENT REPORT ---")
print("name:",a)
print("age:",b)
print("gender:",c)
print("temp:",d)
print("headache:",f)
print("headache level:",headache_level)
print("fever:",e)
print("fever days:",days)
