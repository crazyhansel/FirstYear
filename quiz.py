import tkinter as tk
from tkinter import messagebox

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Quiz")
        self.root.geometry("500x400")
        
        self.questions = [
            {
                "question": "What is the capital of France?",
                "options": ["London", "Berlin", "Paris", "Madrid"],
                "answer": "Paris"
            },
            {
                "question": "Which planet is known as the Red Planet?",
                "options": ["Venus", "Mars", "Jupiter", "Saturn"],
                "answer": "Mars"
            },
            {
                "question": "What is 2 + 2?",
                "options": ["3", "4", "5", "6"],
                "answer": "4"
            },
            {
                "question": "Who painted the Mona Lisa?",
                "options": ["Van Gogh", "Picasso", "Da Vinci", "Michelangelo"],
                "answer": "Da Vinci"
            },
            {
                "question": "What is the largest ocean on Earth?",
                "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
                "answer": "Pacific"
            }
        ]
        
        self.current_question = 0
        self.score = 0
        
        self.question_label = tk.Label(root, text="", wraplength=400, font=("Arial", 14))
        self.question_label.pack(pady=20)
        
        self.radio_var = tk.StringVar()
        self.radio_buttons = []
        for i in range(4):
            rb = tk.Radiobutton(root, text="", variable=self.radio_var, value="", 
                               font=("Arial", 12), command=self.enable_submit)
            rb.pack(anchor="w", padx=100)
            self.radio_buttons.append(rb)
        
        self.submit_button = tk.Button(root, text="Submit", command=self.check_answer, state="disabled")
        self.submit_button.pack(pady=20)
        
        self.score_label = tk.Label(root, text="Score: 0/0", font=("Arial", 12))
        self.score_label.pack(pady=10)
        
        self.next_button = tk.Button(root, text="Next Question", command=self.next_question)
        self.next_button.pack(pady=10)
        
        self.load_question()
    
    def load_question(self):
        if self.current_question < len(self.questions):
            question_data = self.questions[self.current_question]
            self.question_label.config(text=f"Q{self.current_question + 1}: {question_data['question']}")
            
            for i in range(4):
                self.radio_buttons[i].config(text=question_data['options'][i], 
                                           value=question_data['options'][i])
            
            self.radio_var.set("")
            self.submit_button.config(state="disabled")
            self.score_label.config(text=f"Score: {self.score}/{self.current_question}")
        else:
            self.show_results()
    
    def enable_submit(self):
        self.submit_button.config(state="normal")
    
    def check_answer(self):
        selected_answer = self.radio_var.get()
        correct_answer = self.questions[self.current_question]['answer']
        
        if selected_answer == correct_answer:
            self.score += 1
            messagebox.showinfo("Result", "Correct!")
        else:
            messagebox.showerror("Result", f"Incorrect! The correct answer is: {correct_answer}")
        
        self.score_label.config(text=f"Score: {self.score}/{self.current_question + 1}")
        self.submit_button.config(state="disabled")
    
    def next_question(self):
        self.current_question += 1
        if self.current_question < len(self.questions):
            self.load_question()
        else:
            self.show_results()
    
    def show_results(self):
        messagebox.showinfo("Quiz Completed", 
                           f"Your final score: {self.score}/{len(self.questions)}")
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()