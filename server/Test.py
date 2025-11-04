from Generate import generate_response

# Ask the user for a single code snippet
user_code = input("Enter your code snippet: ")

try:
    explanation = generate_response(user_code)
    print("\n=== AI Explanation ===")
    print(explanation)
except Exception as e:
    print(f"Error: {e}")
