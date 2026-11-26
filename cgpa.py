# CGPA Calculator
# UCS745 - Cloud and DevOps Lab

def calculate_cgpa(grades, credits):
    # simple average, rounded to 2 places inside the function itself
    return round(sum(grades) / len(grades), 2)


if __name__ == "__main__":
    grades = [9, 8, 10, 7, 8]
    credits = [4, 3, 4, 2, 3]
    print("Your CGPA is:", round(calculate_cgpa(grades, credits), 2))
