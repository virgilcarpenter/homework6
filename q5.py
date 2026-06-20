# hw6_q5.py

def is_prime(n):
    # Within the function, the variable found will be initially set to False
    found = False
    
    # Loop from 2 to n-1, checking for factors that evenly divide n
    for i in range(2, n):
        if n % i == 0:
            # If a factor is found, flip the value of found to True
            found = True
            
    # Return this value to the calling program
    return found

def main():
    print("Inefficient Prime Number Tester")
    print("-------------------------------")
    
    # The main program will retrieve the input value from the user
    num = int(input("Enter an integer to check (n): "))
    
    # Numbers less than or equal to 1 are not prime
    if num <= 1:
        print(f"{num} is not prime.")
    else:
        # Call the function that evaluates whether the number is prime or not
        has_factor = is_prime(num)
        
        # Hint breakdown: If 'found' came back True, it means a factor WAS found,
        # which means the number is NOT prime. If it is False, it is prime!
        if has_factor == True:
            print(f"{num} is NOT a prime number.")
        else:
            print(f"{num} IS a prime number.")

if __name__ == "__main__":
    main()