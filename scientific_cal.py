import streamlit as st
import math

st.set_page_config(page_title="Scientific Calculator", page_icon="🧮")

st.title("🧮 Scientific Calculator")
st.write("Advanced calculator with scientific functions using Streamlit.")

# Number Inputs
a = st.number_input("Enter first number (A):", value=0.0)
b = st.number_input("Enter second number (B):", value=0.0)

# Operation Selection
operation = st.selectbox(
    "Choose an operation:",
    [
        "Addition (+)",
        "Subtraction (-)",
        "Multiplication (×)",
        "Division (÷)",
        "Power (A^B)",
        "Square Root (√A)",
        "Cube Root (A^(1/3))",
        "A-th Root of B",
        "Log10(A)",
        "Natural Log ln(A)",
        "Exponential e^A",
        "Factorial (A!)",
        "Sine (sin A)",
        "Cosine (cos A)",
        "Tangent (tan A)",
        "Radians → Degrees",
        "Degrees → Radians"
    ]
)

result = None
error = None

try:
    if operation == "Addition (+)":
        result = a + b

    elif operation == "Subtraction (-)":
        result = a - b

    elif operation == "Multiplication (×)":
        result = a * b

    elif operation == "Division (÷)":
        if b == 0:
            error = "❌ Cannot divide by zero!"
        else:
            result = a / b

    elif operation == "Power (A^B)":
        result = a ** b

    elif operation == "Square Root (√A)":
        if a < 0:
            error = "❌ Cannot take square root of a negative number!"
        else:
            result = math.sqrt(a)

    elif operation == "Cube Root (A^(1/3))":
        result = a ** (1/3)

    elif operation == "A-th Root of B":
        if a == 0:
            error = "❌ Root degree A cannot be zero."
        else:
            result = b ** (1 / a)

    elif operation == "Log10(A)":
        if a <= 0:
            error = "❌ Log10 requires input > 0"
        else:
            result = math.log10(a)

    elif operation == "Natural Log ln(A)":
        if a <= 0:
            error = "❌ ln requires input > 0"
        else:
            result = math.log(a)

    elif operation == "Exponential e^A":
        result = math.exp(a)

    elif operation == "Factorial (A!)":
        if a < 0 or int(a) != a:
            error = "❌ Factorial only works for non-negative integers."
        else:
            result = math.factorial(int(a))

    elif operation == "Sine (sin A)":
        result = math.sin(a)

    elif operation == "Cosine (cos A)":
        result = math.cos(a)

    elif operation == "Tangent (tan A)":
        result = math.tan(a)

    elif operation == "Radians → Degrees":
        result = math.degrees(a)

    elif operation == "Degrees → Radians":
        result = math.radians(a)

except Exception as e:
    error = str(e)

# Output Section
st.subheader("Result")
if error:
    st.error(error)
elif result is not None:
    st.success(f"Result: **{result}**")
