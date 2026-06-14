import math
#hatt
def analyze_number(n):
    results = {}

    # 1. Even and Odd Checker
    results['parity'] = "Even" if n % 2 == 0 else "Odd"

    # 2. Palindrome Checker (Works for any length)
    s = str(abs(n))
    results['is_palindrome'] = s == s[::-1]

    # 3. Prime Number Checker (Using Loops and Modulo)
    is_prime = True
    if n < 2:
        is_prime = False
    else:
        # Optimization: Only check up to the square root of n
        for i in range(2, int(math.sqrt(n)) + 1):
            if n % i == 0:
                is_prime = False
                break
    results['is_prime'] = is_prime

    # 4. Perfect Number Checker
    # (A number equal to the sum of its proper divisors, e.g., 6 = 1+2+3)
    divisors_sum = sum([i for i in range(1, n) if n % i == 0])
    results['is_perfect'] = (divisors_sum == n and n != 0)

    # 5. Armstrong Number Checker (e.g., 153 = 1^3 + 5^3 + 3^3)
    digits = [int(d) for d in str(abs(n))]
    power = len(digits)
    results['is_armstrong'] = sum(d**power for d in digits) == abs(n)

    return results

def main():
    print("--- 🔢 Universal Number Analyst 🔢 ---")
    
    while True:
        user_input = input("\nEnter a number to analyze (or 'exit' to quit): ")
        
        if user_input.lower() == 'exit':
            break
            
        try:
            num = int(user_input)
            data = analyze_number(num)
            
            print(f"\nAnalysis for: {num}")
            print(f"  • Type: {data['parity']}")
            print(f"  • Palindrome: {'Yes' if data['is_palindrome'] else 'No'}")
            print(f"  • Prime: {'Yes' if data['is_prime'] else 'No'}")
            print(f"  • Perfect Number: {'Yes' if data['is_perfect'] else 'No'}")
            print(f"  • Armstrong Number: {'Yes' if data['is_armstrong'] else 'No'}")
            
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

if __name__ == "__main__":
    main()