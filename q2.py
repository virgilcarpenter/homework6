# hw6_q2.py

def main():
    print("Telly Monster's Triangle Identifier!")
    print("-----------------------------------")
    
    side1 = float(input("Enter the length of side 1: "))
    side2 = float(input("Enter the length of side 2: "))
    side3 = float(input("Enter the length of side 3: "))
    
    print("-----------------------------------")
    
    # Check for Equilateral
    if side1 == side2 and side2 == side3:
        print("Telly says: This is an EQUILATERAL triangle!")
        
    # Check for Isosceles
    elif side1 == side2 or side2 == side3 or side1 == side3:
        print("Telly says: This is an ISOSCELES triangle!")
        
    # If neither, it must be Scalene
    else:
        print("Telly says: This is a SCALENE triangle!")

if __name__ == "__main__":
    main()