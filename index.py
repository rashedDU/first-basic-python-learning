#print("hello world")

#x = "I Love My Country Bangladesh"
#print(x[5])
#print(x[-6:-2])
#print(x.capitalize())
#print(x.upper())
#print(x.lower())
#print(x.title())
#print(len(x))
#print(x.index('v'))
#print(x.find('v'))
#print(x.split())
#print(x.strip())

#a = input("Enter Your Name: ")
#b = input("Enter Your Age: ")
#c = input("Enter Your Subject: ")
#print(f'My Name is {a}, I am {b} years old, I am learning {c}')
#print(f'My Name is {x}, I am {y} Years Old, I am learning {z}')     

#produt = float(input("Enter Product Value: "))
#disc = float(input("Discount Rate"))
#print() 

# Health Status according to BMI
# a = float(input("Enter your Weight by KG: "))
# b = float(input("Enter Your Height by Inches: "))
# c = (a-b)
# if c < 0:
#          print("Your Weight very low. Concentrate to having healthy food")
# elif 0 < c <= 5:
#         print("Health Status Good. Take care of Your health")
# elif  5 < c <= 10:
#         print("Your body gethering bad fat. You must be careful")
# elif 10 < c <= 20:
#         print("Your Health going to be obesity. Please, Run minimum 40 minutes a day.")
# else :
#     print("You must take advice from expert Dr.")
   
#strong or week Passcode
# a = input("Enter Your Password: ")
# b = len(a)
# if b < 6:
#     print("Your Pass Code is Week!")
# else :
#     print("strong Pass Code!")

# if digit i love you
#a = input("enter something: ")
# if a.isdigit():
#     print("I LoVe You")
# else :
#     print("Go to Hell!!")

# Like a grocery shop
product = float(input("Enter Product Price: "))
disc_rate = float(input("Enter Discount Rate: "))
t_disc = (product * disc_rate)/100
net_product = product - t_disc
print(f"Net Product Price: {net_product}")
client_note = int(input("Enter Client Given Note Amount: "))
change = client_note - net_product
print(f"Client Total Change Back: {change}")
