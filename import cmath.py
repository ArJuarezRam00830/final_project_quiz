import cmath
import math

#using math and cmath because to separate real number calculations from complex number calculations.
#each question has an answer and 2 hints.
question = "Convert z = 4(cos 135° + i sin 135°) to the form a + bi."
answer = 4 * cmath.exp(1j * math.radians(135))
hints = [
    "Hint 1: Use the reference angle 45° and remember cosine is negative in the second quadrant.",
    "Hint 2: Multiply cos 135° and sin 135° by the modulus, 4.",
]

print("Question 1:", question)

for attempt in range(3):
    try:
        a = float(input("Enter a: "))
        b = float(input("Enter b: "))
    except ValueError:
        print("Please enter numbers.")
        continue
#expected to recieve numbers for the question, down, will reveal the value of these numbers. 
#info given by https://docs.python.org/3/library/cmath.html
    if math.isclose(a, answer.real, abs_tol=0.01) and math.isclose(b, answer.imag, abs_tol=0.01):
        print("Correct!")
        break
#The break statement in Python immediately stops the execution of the nearest enclosing for or while loop
#https://www.w3schools.com/python/ref_keyword_break.asp
    if attempt < len(hints):
        # is a built-in function that returns the number of items in an object as an integer
        print("Not quite.", hints[attempt])
else:
    print(f"The answer is {answer.real:.3f} + {answer.imag:.3f}i, or -2√2 + 2√2 i.")
    