
count = 0
total = 0
def calculate_average(student_average):
     global total,count
     total += student_average
     count += 1
     average = total/count
     if student_average > 20 or student_average < 0: 
        print("this is wrong") 
     return(average)
    
     



while True: 
 student= input("Enter your score:")
 if student.lower() == "exit":
    break
 student_average = float(student)
    

result = calculate_average(student_average)
if result >= 10:
   print(result)
   print("you are pass")
else:
   print("your not pass.")