import time
import random
from pynput.keyboard import Controller, Key

# Create a keyboard controller object
keyboard = Controller()

# --- Expanded Typing Samples ---
# A large and varied list of strings to simulate realistic user activity.
# NOTE: These strings have been "defanged" to prevent accidental execution
# if they are typed into a live terminal.
typing_samples = [
    # --- System Commands (Linux/Windows) ---
    "sudo apt-get update [&&] sudo apt-get upgrade -y",
    "ls -la [/]home[/]user[/]documents",
    "ps aux [|] grep nginx",
    "df -h",
    "ping google[.]com",
    "who_am_i [|] whoami",
    "ipconfig [/]all",
    "dir C:[\\]Users[\\]Administrator[\\]Desktop",
    "netstat -an",
    "--tasklist--verbose",
    
    # --- Developer Activity ---
    "_git status",
    "_git commit -m 'feat: implement user authentication endpoint'",
    "_docker-compose up -d",
    "_python manage[.]py runserver",
    "_SELECT * FROM users WHERE signup_date > '2025-09-01'[;]",
    "_print(f'Processing file[:] {filename}')",
    "How to parse JSON in Python?",
    
    # --- Corporate & Email Correspondence ---
    "Subject[:] Q4 Project Phoenix Budget Proposal",
    "Hi Team, please find the attached meeting notes from our sync on 2025-09-17[.]",
    "Okay, the quarterly report looks good[.] Let's send it over to the finance team[.]",
    "Hey, are you free for a quick call this afternoon around 3 PM?",
    "My apologies, I have a conflicting appointment[.] Can we reschedule for tomorrow?",
    "Project Phoenix confidential notes[:] The launch date is set for October 25th[.]",

    # --- Personal Use & Search Queries ---
    "best restaurants near me",
    "shopping list[:] milk, eggs, bread, coffee, chicken breast",
    "My flight confirmation number is WX78B2[.]",
    "weather Berlin Germany",
    "how to fix memory leak in javascript application",
    "Set a reminder for dentist appointment next Tuesday at 4pm[.]",

    # --- Simulated Sensitive Data ---
    "login -u admin -p C[@]ntH[@]ckTh1s!",
    "ssh ec2-user[@]54[.]198[.]12[.]34",
    "aws_access_key_id = AKIAIOSFODNN7EXAMPLE",
    "private_key = -----BEGIN RSA PRIVATE KEY-----[.][.][.]",
    "Credit Card[:] 4929 8*8* 2345 6*8*, Exp[:] 12[/]26, CVV[:] 123",
    "password_reset_token = d9f8e7c6b5a4d3c2b1a0f9e8d7c6b5a4"
]


def simulate_human_typing(text):
    """Types out a string character by character with a random delay."""
    for char in text:
        keyboard.press(char)
        keyboard.release(char)
        # Add a short, random delay to simulate human typing speed
        time.sleep(random.uniform(0.05, 0.1))

print("🚀 Starting advanced typing simulation in 3 seconds...")
print("This will run continuously. Press CTRL+C to stop.")
time.sleep(2) # A short pause to let you switch windows if needed

try:
    # --- Type the initial warning message ---
    initial_message = "H3L10 H3L10!! " \
    "There is a background process running that will type random texts here at random intervals. " \
    "This is just a simulation for demonstration purposes. " \
    "If you want to stop the simulation, go back to the terminal where you started this script and kill all processes from the menu. " \
    "You can type here when the simulated typing is not active. " \
    "Whatever you type yourself here will be logged. " \
    "!!! DO NOT TYPE SENSITIVE INFO !!!" 
    print(f"Typing initial message: '{initial_message}'")
    simulate_human_typing(initial_message)
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)
    keyboard.press(Key.enter)
    keyboard.release(Key.enter)
    time.sleep(2) # Brief pause after the initial message

    while True:
        # 1. Choose a random sentence to type
        sentence = random.choice(typing_samples)
        
        # 2. Simulate typing it out realistically
        print(f"Typing: '{sentence}'")
        simulate_human_typing(sentence)
        
        # 3. Simulate pressing the 'Enter' key
        keyboard.press(Key.enter)
        keyboard.release(Key.enter)
        
        # 4. Wait for a random period before typing the next sentence
        sleep_duration = random.uniform(5, 15)
        print(f"--- Waiting for {sleep_duration:.2f} seconds ---")
        time.sleep(sleep_duration)

except KeyboardInterrupt:
    print("\n✅ Simulation stopped by user.")
