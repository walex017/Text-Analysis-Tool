# Text-Insight-Tool
A simple string analysis program for counting words and vowels.

## 📄 Project Report (SDLC)

**Name:** Odeseye Olawale Abdulrahim
**Matric Number:** 24/146706
**Department:** Computer Science

### Phase 1: Requirements Analysis
The objective is to create a tool that analyzes a user-provided sentence.
**Requirements:**
1.  **Input:** Accept a string of text from the user.
2.  **Processing:**
    *   Count the total number of words.
    *   Count the total number of characters (excluding spaces).
    *   Count the number of vowels (a, e, i, o, u).
3.  **Output:** Display the three calculated metrics clearly.

### Phase 2: System Design
The system is designed around a single processing function to keep the logic simple.

*   **Logic Function:** A function named `compute_metrics` will handle the math.
*   **Key Variables:**
    *   `raw_text`: The input string from the user.
    *   `word_count`: Calculated by splitting the string by spaces.
    *   `vowel_tally`: An integer counter incremented when a vowel is found.
*   **User Interface:** A simple loop named `app_entry_point` that asks the user for input or to exit.

### Phase 3: Implementation
The project is implemented in Python 3.
*   **String Manipulation:** Used the `.split()` method to separate words.
*   **Iteration:** Used a `for` loop to check every character against a defined string of vowels (`"aeiouAEIOU"`).
*   **Cleaning:** Used `.replace(" ", "")` to count characters without spaces to ensure accuracy.

### Phase 4: Testing
**Test Case 1:**
*   **Input:** "Hello World"
*   **Expected Output:** Words: 2, Characters: 10, Vowels: 3.
*   **Actual Result:** Matches expectation.

**Test Case 2:**
*   **Input:** "Python"
*   **Expected Output:** Words: 1, Characters: 6, Vowels: 1 (o).
*   **Actual Result:** Matches expectation.

### Phase 5: Deployment
The program is contained in `text_analyzer.py` and runs in the command line window.

---

## How to Run

1.  Open your terminal/command prompt.
2.  Type: `python text_analyzer.py`
3.  Enter a sentence when prompted.
