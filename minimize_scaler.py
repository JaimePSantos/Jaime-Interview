from scipy.optimize import minimize_scalar
# Define the new objective function
def negated_function(x):
    return (-1) * (-(x**2) + 3*x - 5)

# Maximize the negated function
result = minimize_scalar(negated_function)

# Print the result
print(f"The maximum is {result.x:.2f} in two decimals")