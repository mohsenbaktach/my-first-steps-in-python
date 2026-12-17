def add_grade(grades):
    g = float(input("What's the grade? "))
    while g > 20 or g < 0:
        print("Grade must be between 0 and 20")
        g = float(input("What's the grade? "))
    grades.append(g)

def show_grades(grades):
    if len(grades) == 0:
        print("No grades yet")
        return
    for i in range(len(grades)): # you can print the list directly but the position i give it more aesthetics
        print(i + 1, ":", grades[i])

def average(grades):
    if len(grades) == 0:
        print("No grades yet")
        return
    print(f"The average is {sum(grades)/len(grades):.2f}")

def best_worst(grades): #you can also use max and min functions
    if len(grades) == 0:
        print("No grades yet")
        return
    best = grades[0]
    worst = grades[0]
    for i in range(1,len(grades)):
        if grades[i] > best :
            best = grades[i]
        elif grades [i] < worst :
            worst = grades[i]
    print(f"the best grade is {best}")
    print(f"the worst grade is {worst}")
 
def main():
    grades = []
    while True:
        print("\n1. Add a grade")
        print("2. Show grades")
        print("3. Average")
        print("4. Best and worst")
        print("0. Exit")
        choice = input("Your choice: ")

        if choice == "1":
            add_grade(grades)
        elif choice == "2":
            show_grades(grades)
        elif choice == "3":
            average(grades)
        elif choice == "4":
            best_worst(grades)
        elif choice == "0":
            print("Bye")
            break
        else:
            print("Invalid choice")
main()