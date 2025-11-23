# Task-1: Welcome message
print("Welcome to my Python program!")  #welcome message

# Task-2 to 5: Ask input, calculate weekly study hours, and handle errors
try:
    hours = input("How many hours did you study today? ")  #ask user for input study hours
    hours = float(hours)    #convert input to float

# Task-3: Calculate weekly study hours
    weekly_hours = hours * 7    #calculate weekly study hours

# Task-4: Display weekly study hours
    print(f"You are on track to study {weekly_hours} hours this week.")  #display weekly study hours
    
# Task-5: Handle non-numeric input error
except ValueError:  #handle non-numeric input
    print("Please enter a valid number.")   #error message
    exit()  #exit program