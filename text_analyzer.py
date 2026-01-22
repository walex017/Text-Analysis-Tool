# Odeseye Olawale Abdulrahim
# 24/146706
# Computer Science
def compute_metrics(raw_text):
    """
    Analyzes the string and prints the stats.
    Matches Phase 2: Logic Function.
    """
    if not raw_text.strip():
        print("Error: Input cannot be empty.")
        return

    # 1. Calculate Word Count
    words_list = raw_text.split()
    word_count = len(words_list)

    # 2. Calculate Character Count (excluding spaces)
    # Matches Phase 3: Cleaning
    chars_no_spaces = raw_text.replace(" ", "")
    char_count = len(chars_no_spaces)

    # 3. Calculate Vowels
    vowel_tally = 0 # Matches Phase 2: Key Variables
    vowels = "aeiouAEIOU"
    
    for char in raw_text:
        if char in vowels:
            vowel_tally += 1

    # Output Results
    print("\n--- ANALYSIS RESULTS ---")
    print(f"Total Words:      {word_count}")
    print(f"Total Characters: {char_count}")
    print(f"Total Vowels:     {vowel_tally}")
    print("------------------------\n")

def app_entry_point():
    """
    Main loop for the application.
    Matches Phase 2: User Interface.
    """
    print("Welcome to Text-Insight-Tool")
    
    while True:
        raw_text = input("Enter a sentence (or type 'exit' to quit): ")
        
        if raw_text.lower() == 'exit':
            print("Goodbye!")
            break
            
        compute_metrics(raw_text)

if __name__ == "__main__":
    app_entry_point()
