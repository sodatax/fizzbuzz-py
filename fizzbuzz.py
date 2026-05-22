print("Enter a number between 1-100")
userNum = int(input())

def fizzbuzz(num):
    if num>100 or num < 1:
        print("Please enter a number between 1-100.")
    if num%3 == 0 and num%5 == 0:
        return print("fizzbuzz")
    elif num%3 == 0:
        return print("fizz")
    elif num%5 == 0:
        return print("buzz")

fizzbuzz(userNum)