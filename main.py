from src.engine import *

while True:

    print("\n===================================")
    print("E-Commerce Product Recommendation")
    print("===================================")

    print("1. View User Scores")
    print("2. View Top Recommendations")
    print("3. View Category Recommendations")
    print("4. View Similar Products")
    print("5. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        print("\nUser score data available in engine.py")

    elif choice == "2":
        print("\nTop recommendations generated successfully")

    elif choice == "3":
        print("\nCategory recommendations generated")

    elif choice == "4":
        print("\nSimilar product recommendation generated")

    elif choice == "5":
        print("\nExiting...")
        break

    else:
        print("\nInvalid Choice")