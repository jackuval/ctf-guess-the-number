import requests

TARGET_URL = "http://127.0.0.1:5001"

def solve_ctf():
    """
    Solves the 'Guess the Number' CTF using a binary search algorithm.
    """
    print(f"[+] Starting CTF solver for: {TARGET_URL}")
    low = 1
    high = 100
    attempts = 0

    while low <= high:
        attempts += 1
        guess = (low + high) // 2
        print(f"[+] Attempt #{attempts}: Guessing {guess}...")

        try:
            response = requests.get(TARGET_URL, params={'guess': guess})
            response.raise_for_status()
            content = response.text

            if "Too low" in content:
                print("    -> Server says: Too low!")
                low = guess + 1
            elif "Too high" in content:
                print("    -> Server says: Too high!")
                high = guess - 1
            elif "Congratulations" in content:
                print(f"\\n[+] SUCCESS! Found the secret number: {guess}")
                flag_start = content.find("flag{")
                flag_end = content.find("}") + 1
                flag = content[flag_start:flag_end]
                print(f"[+] Found the flag: {flag}")
                return flag
            else:
                print("[-] ERROR: Unexpected response from server.")
                print(content)
                return None

        except requests.exceptions.RequestException as e:
            print(f"[-] ERROR: Failed to connect to the target. Is the CTF app running?")
            print(f"   Details: {e}")
            return None

    print("[-] FAILURE: Could not find the number within the expected range.")
    return None

if __name__ == '__main__':
    solve_ctf()
