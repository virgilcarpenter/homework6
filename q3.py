# hw6_q3.py

def main():
    # Prompt the user for their age
    age = int(input("Enter your age: "))
    
    # Classify based on the age using sequential decisions
    if age < 0:
        print("Invalid age entered.")
        
    elif age <= 12:
        print("You are a child.")
        
    elif age <= 19:
        print("You are a teenager.")
        
    elif age <= 65:
        print("You are an adult.")
        
    else:
        # This handles ages 66 and older
        print("You are a senior.")
        
        # Check if they qualify for the Smucker's jar highlight
        if age >= 100:
            print("Congratulations for appearing on the Smucker’s jar!")

if __name__ == "__main__":
    main()