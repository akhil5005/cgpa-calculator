# CGPA Calculator
# UCS745 - Cloud and DevOps Lab

def calculate_cgpa(grades, credits):
    # weighted CGPA -> each subject counts as per its credits
    weighted_sum = 0
    for g, c in zip(grades, credits):
        weighted_sum += g * c
    return weighted_sum / sum(credits)


if __name__ == "__main__":
    grades = [9, 8, 10, 7, 8]
    credits = [4, 3, 4, 2, 3]
    print("Your CGPA is:", round(calculate_cgpa(grades, credits), 2))
