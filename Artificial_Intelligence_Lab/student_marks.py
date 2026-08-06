print("Enter the marks of the students\n")

Chemistry=float(input("Enter the marks of Chemistry"))
Mechanics=float(input("Enter the marks of Mechanics "))
PPS=float(input("Enter the  marks of PPS "))
Maths=float(input("Enter the  marks of Maths "))
Physics=float(input("Enter the marks of Physics "))

percentage=(((Chemistry+Mechanics+PPS+Maths+Physics)/500)*100)

print("The percentage obtained by student is:",percentage)

if percentage >= 75:
	print("Distinction")
elif percentage >40:
	print("class II")
elif percentage < 65:
	print("classII")
else:
	print("class I")
	
