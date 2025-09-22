import csv
import random
import pyttsx3
import os
import time

def speak_block(text, also_print=True):
    """Speaks text completely before continuing, and prints if enabled"""
    if also_print:
        print(text)
    engine = pyttsx3.init()
    engine.setProperty("rate", 150)   # moderate speed
    engine.setProperty("volume", 1.0)
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)
    engine.say(text)
    engine.runAndWait()
    time.sleep(0.3)

# 📂 Load MCQs from CSV
def load_mcqs(filename):
    mcqs = []
    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            mcqs.append(row)
    return mcqs

# 🎓 Run Quiz
def run_quiz(mcqs, start_q):
    score = 0
    total = len(mcqs) - (start_q - 1)

    # Feedback lists (printed only)
    positive_feedback = ["✅ Great job!", "🎉 Good work!", "👏 Nice!!", "🔥 Excellent!", "👍 Well done!"]
    negative_feedback = ["❌ Oops, that's wrong!", "😕 Try again!", "⚠️ Incorrect!", "😬 Not quite right.", "🚫 Better luck next time!"]

    for i in range(start_q - 1, len(mcqs)):
        mcq = mcqs[i]
        question = f"Q{i+1}: {mcq['question']}"

        # Print text
        print(f"\n{question}")
        print(f"A. {mcq['optionA']}")
        print(f"B. {mcq['optionB']}")
        print(f"C. {mcq['optionC']}")
        print(f"D. {mcq['optionD']}")

        # Speak only question (not options)
        speak_block(question, also_print=False)

        # User input
        user_answer = input("Your answer (A/B/C/D): ").strip().upper()

        if user_answer == mcq['answer'].upper():
            feedback = random.choice(positive_feedback)
            print(feedback)
            score += 1
        else:
            correct_option = mcq[f"option{mcq['answer']}"]
            feedback = random.choice(negative_feedback)
            print(feedback)
            print(f"👉 Correct Answer: {mcq['answer']} - {correct_option}")

    # Final result
    result_text = f"\n🎯 You got {score} correct out of {total} questions."
    print(result_text)
    speak_block(result_text, also_print=False)

# 🚀 Main
if __name__ == "__main__":
    # Startup greeting (printed + spoken)
    greet_text = "Hello Students. Let's learn Python"
    speak_block(greet_text)

    while True:
        # Auto-detect modules (all CSV files in current folder)
        modules = [f for f in os.listdir() if f.endswith(".csv")]
        if not modules:
            print("⚠️ No CSV modules found in this folder.")
            break

        # Show available modules
        print("\n📚 Available Modules:")
        for idx, m in enumerate(modules, 1):
            print(f"{idx}. {m}")

        # Module selection prompt (printed only)
        print("\nWhich module do you want to begin? Or type exit to quit.")
        choice = input("Enter module number (or 'exit' to quit): ").strip().lower()

        if choice in ["exit", "quit", "bye"]:
            goodbye_text = "Goodbye Students. Happy Learning!"
            print(goodbye_text)
            speak_block(goodbye_text, also_print=False)
            break

        if not choice.isdigit() or int(choice) < 1 or int(choice) > len(modules):
            print("⚠️ Invalid choice. Please enter a valid module number.")
            continue

        selected_module = modules[int(choice) - 1]
        mcqs = load_mcqs(selected_module)

        # Starting question prompt (printed + spoken)
        prompt_text = "Which question number do you want to begin with?"
        start_q = input("Enter starting question number (or 'exit' to quit): ").strip().lower()

        if start_q in ["exit", "quit", "bye"]:
            goodbye_text = "Goodbye Students. Happy Learning!"
            print(goodbye_text)
            speak_block(goodbye_text, also_print=False)
            break

        if not start_q.isdigit() or int(start_q) < 1 or int(start_q) > len(mcqs):
            print("⚠️ Invalid question number. Starting from question 1.")
            start_q = 1
        else:
            start_q = int(start_q)

        # Run quiz
        run_quiz(mcqs, start_q)
