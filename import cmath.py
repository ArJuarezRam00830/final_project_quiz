import cmath
import math

# Each question has an answer and 2 hints.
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

    if math.isclose(a, answer.real, abs_tol=0.01) and math.isclose(b, answer.imag, abs_tol=0.01):
        print("Correct!")
        break

    if attempt < len(hints):
        print("Not quite.", hints[attempt])
else:
    print(f"The answer is {answer.real:.3f} + {answer.imag:.3f}i, or -2√2 + 2√2 i.")
    