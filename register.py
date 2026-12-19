
courses = [
    "Python Programming",
    "Java Programming",
    "Web Development",
    "Data Science",
    "C Programming"
]

fees = [3000, 4000, 2500, 5000, 2000]

registered_courses = []

print("===== COURSE REGISTRATION SYSTEM =====")

name = input("Enter Student Name: ")
roll_no = input("Enter Roll Number: ")
year: str = input("Enter student year: ")

while True:

    print("\n===== MAIN MENU =====")
    print("1. View Available Courses")
    print("2. Register for a Course")
    print("3. View Registered Courses")
    print("4. Cancel Course Registration")
    print("5. Search Available Course")
    print("6. Display Total Registered Courses")
    print("7. Display Total Course Fees")
    print("8. Exit")

    try:
        choice = int(input("\nEnter your choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    
    if choice == 1:
        print("\nAvailable Courses:")

        for i in range(len(courses)):
            print(i + 1, ".", courses[i],
                  "- Rs.", fees[i])

    
    elif choice == 2:
        print("\nAvailable Courses:")

        for i in range(len(courses)):
            print(i + 1, ".", courses[i],
                  "- Rs.", fees[i])

        course_choice = int(input("Select Course (1-5): "))

        if course_choice >= 1 and course_choice <= 5:

            course = courses[course_choice - 1]

            if course not in registered_courses:
                registered_courses.append(course)

                print("Course Registered Successfully!")
                print("Selected Course:", course)
                print("Course Fee: Rs.",
                      fees[course_choice - 1])

            else:
                print("You have already registered!")

        else:
            print("Invalid Course Selection!")

    
    elif choice == 3:
        print("\nStudent Name:", name)
        print("Roll Number:", roll_no)

        print("\nRegistered Courses # 5. Search Available Cour:")

        if len(registered_courses) == 0:
            print("No courses registered.")

        else:
            for course in registered_courses:
                print("-", course)

   
    elif choice == 4:
        course = input("Enter course name to cancel: ")

        if course in registered_courses:
            registered_courses.remove(course)
            print("Course Cancelled Successfully!")

        else:
            print("Course not found!")

   
    elif choice == 5:
        search = input("Enter course name to search: ")

        if search.lower() in [c.lower() for c in courses]:
            index = [c.lower() for c in courses].index(search.lower())

            print("Course Found!")
            print("Course Name:", courses[index])
            print("Course Fee: Rs.", fees[index])

        else:
            print("Course Not Available!")


    elif choice == 6:
        print("Total Registered Courses:",
              len(registered_courses))

   
    elif choice == 7:
        total_fees = 0

        for course in registered_courses:
            index = courses.index(course)
            total_fees = total_fees + fees[index]

        print("Total Course Fees: Rs.", total_fees)

   
    elif choice == 8:
        print("\nThank you for using Course Registration System!")
        break

    else:
        print("Invalid Choice! Please try again.")
