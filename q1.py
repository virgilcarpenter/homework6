# hw6_q1.py

def chaos(k, x, n):
    print("\nPrinting results:")
    for i in range(n):
        x = k * x * (1 - x)
        print(x)

def main():
    print("This program prints chaotic numbers.")
    
    user_k = float(input("Enter rate (k): "))
    user_x = float(input("Enter start value between 0 and 1 (x): "))
    user_n = int(input("How many numbers to print (n): "))
    
    # --- CHAPTER 6 MODIFICATION: Check if x is within range ---
    if user_x < 0 or user_x > 1:
        print("Error: The starting value must be between 0 and 1")
        exit()  # This stops the program 
        
    chaos(user_k, user_x, user_n)

if __name__ == "__main__":
    main()