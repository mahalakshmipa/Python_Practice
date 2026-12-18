class ClassPractices:

    # 1. Print Sub-fields in AI
    def subFields():
        AIList = [
            "Machine Learning",
            "Neural Networks",
            "Vision",
            "Robotics",
            "Speech Processing",
            "Natural Language Processing",
        ]
        print("Sub-Fields in AI are:")
        for dms in AIList:
            print(dms)

    # 2. Check whether a given number is odd or even
    def OddEven():
        try:
            num = int(input("\nEnter a number: "))
            if num % 2 == 0:
                print(num, "is an Even Number")
            else:
                print(num, "is an Odd Number")
        except Exception as e:
            print(f"Error Type: {type(e).__name__}")
            print(f"Error Message: {e}")

        choice = (
            input("Do you want to continue? Enter (y/n): ").strip().lower()
        )
        if choice == "y":
            self.OddEven()
        else:
            print("Program ended")

    # 3. Check marriage eligibility based on gender and age
    def Eligible():
        try:
            Gender = (
                input("\nEnter Your Gender (Male/Female): ").strip().lower()
            )
            if Gender not in ["female", "male"]:
                print("Please enter a valid gender (Male or Female).")
                return  # Stops the function early if gender is invalid

            Age = int(input("Enter your Age: "))

            if Gender == "female":
                if Age >= 18:
                    print("Eligible to Get Married")
                else:
                    print("Not Eligible to Get Married")
            elif Gender == "male":
                if Age >= 21:
                    print("Eligible to Get Married")
                else:
                    print("Not Eligible to Get Married")
        except Exception as e:
            print(f"Error Type: {type(e).__name__}")
            print(f"Error Message: {e}")

    # 4. Calculate the percentage of 10th marks
    def percentage():
        Mymarks = [88, 76, 91, 78, 91]
        n = 0
        for m in Mymarks:
            n += m

        print("\nTotal Marks:", n)
        pct = (n / 500) * 100
        print("My 10th mark Percentage is:", pct, "%")

    # 5. Print area and perimeter of a triangle
    def triangle():
        hgt = 32
        bth = 44
        tri_area = 0.5 * (hgt * bth)
        print("\nTriangle Area Formula = (base * height) / 2")
        print("Triangle height =", hgt)
        print("Triangle base =", bth)
        print("Area of Triangle:", tri_area)

        h1 = 2
        h2 = 2
        b = 4
        print("Triangle side length 1 is:", h1)
        print("Triangle side length 2 is:", h2)
        print("Triangle Base length is:", b)
        p = h1 + h2 + b
        print("Perimeter of the Triangle is:", p)


# Create an object of the class and call the functions
#practice = ClassPractices()
#practice.subFields()
#practice.OddEven()
#practice.Eligible()
#practice.percentage()
#practice.triangle()
