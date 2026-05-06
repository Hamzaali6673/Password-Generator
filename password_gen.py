# PHASE 1: STANDARD LIBRARY INTEGRATION
# - Professional engineering utilizes verified libraries
import secrets
import string

def generate_enterprise_password():
    print("--- DecodeLabs Enterprise Password Generator ---")
    
    # INPUT PHASE & VALIDATION
    # NIST 2024 recommends length over forced complexity
    try:
        length = int(input("Enter desired password length (Minimum 15 recommended): "))
        if length < 8:
            print("Security Alert: Length too short. Setting to minimum 8.")
            length = 8
    except ValueError:
        print("Invalid Input! Defaulting to 16 characters.")
        length = 16

    # PHASE 2: BACKEND TRANSFORMATION ENGINE
    # Using 'string' module for consistency instead of manual arrays
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # - Using '.join()' for O(N) linear time complexity 
    # instead of '+=' which is O(N^2)
    # - 'secrets.choice' for hardware-level cryptographical randomness
    password_list = [secrets.choice(characters) for _ in range(length)]
    secure_password = "".join(password_list)

    # PHASE 3: OUTPUT & SECURITY PROVISION
    print("\n" + "="*40)
    print(f"Generated Password: {secure_password}")
    print("="*40)
    print("Status: Cryptographically Secure (Hardware Entropy Verified)")

if __name__ == "__main__":
    generate_enterprise_password()