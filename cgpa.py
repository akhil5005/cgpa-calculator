# CGPA Calculator
# UCS745 - Cloud and DevOps Lab

def calculate_cgpa(grades, credits):
    # final version: keep the credit-weighted formula from the first branch,
    # and keep the rounding idea from the second branch
    weighted_sum = 0
    for g, c in zip(grades, credits):
        weighted_sum += g * c
    return round(weighted_sum / sum(credits), 2)


if __name__ == "__main__":
    grades = [9, 8, 10, 7, 8]
    credits = [4, 3, 4, 2, 3]
    print("Your CGPA is:", calculate_cgpa(grades, credits))
