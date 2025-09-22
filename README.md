# MCQ_Trainer_Bot
An interactive quiz trainer that helps students practice Python MCQs (or any subject).
The bot reads questions from CSV files, speaks the questions aloud, and gives instant feedback with both text and voice.

✨ Features

📂 Module-based learning → each CSV file is treated as a quiz module.

🔊 Text-to-Speech (TTS) → reads out the questions and results.

🎯 Scoring system → final result after completing the quiz.

🔁 Looping workflow → after completing one module, choose another.

👋 Graceful exit → quit anytime with exit, quit, or bye.

🛠️ Requirements

Python 3.8+

Libraries:

pip install pyttsx3


(No internet required since everything is offline.)

📂 CSV File Format

Each module should be a .csv file with this format:

question,optionA,optionB,optionC,optionD,answer
What is the capital of France?,Paris,London,Berlin,Madrid,A
Which data structure uses FIFO?,Stack,Queue,Tree,Graph,B


answer should be A, B, C, or D.

Save multiple CSVs (like module1.csv, module2.csv) in the same folder.

▶️ Usage

Place your CSV modules in the same folder as the script.

Run:

python mcq_trainer.py


Example interaction:

Hello Students. Let's learn Python

📚 Available Modules:
1. module1.csv
2. module2.csv

Which module do you want to begin? Or type exit to quit.
Enter module number (or 'exit' to quit): 1

Which question number do you want to begin with?
Enter starting question number (or 'exit' to quit): 1

Q1: What is the capital of France?
A. Paris
B. London
C. Berlin
D. Madrid
Your answer (A/B/C/D): A
✅ Great job!

🔧 Future Improvements

🎙️ Add speech-to-text for spoken answers.

🌐 Build a web version using Flask/FastAPI.

📊 Save scores across modules for progress tracking.

🎨 Add GUI with Tkinter or PyQt for easier use.
