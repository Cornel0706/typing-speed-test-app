import customtkinter as ctk
import random
from tkinter import messagebox
from texts import sentences

class TypingSpeedApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # GUI Window
        self.title("Speed Typing Test")
        self.geometry("800x600")

        # Start variables
        self.target_text = random.choice(sentences)
        self.timer_running = False
        self.time_left = 60
        self.mistakes = 0
        self.timer_id = None

        # UI Elements
        self.setup_ui()

    def setup_ui(self):
        # Target Text Label
        self.label = ctk.CTkLabel(self, text=self.target_text, font=("Arial", 20), wraplength=700)
        self.label.pack(pady=40)

        # Typing Box
        self.textbox = ctk.CTkTextbox(self, width=600, height=150, font=("Arial", 16))
        self.textbox.pack(pady=10)
        self.textbox.bind("<KeyRelease>", self.start_test)

        # Timer Label
        self.crono_label = ctk.CTkLabel(self, text=f"Time left: {self.time_left}s", font=("Arial", 24, "bold"))
        self.crono_label.pack(pady=20)

        # Reset Button
        self.reset_btn = ctk.CTkButton(self, text="Reset", command=self.reset, fg_color="#444", hover_color="#666")
        self.reset_btn.pack(pady=20)

    def start_test(self, event):
        # 1. Start timer on first key press
        if not self.timer_running:
            self.timer_running = True
            self.countdown()

        # 2. Check if user finished the text (Length-based stop)
        user_input = self.textbox.get("1.0", "end-1c")
        if len(user_input) >= len(self.target_text):
            self.stop_timer()
            self.calculate_results()

    def countdown(self):
        if self.time_left > 0:
            self.time_left -= 1
            self.crono_label.configure(text=f"Time left: {self.time_left}s")
            self.timer_id = self.after(1000, self.countdown)
        else:
            self.timer_running = False
            self.calculate_results()

    def stop_timer(self):
        if self.timer_id:
            self.after_cancel(self.timer_id)
            self.timer_id = None
        self.timer_running = False

    def calculate_results(self):
        self.textbox.configure(state="disabled")
        user_input = self.textbox.get("1.0", "end-1c")
        target = self.target_text

        # 1. Comparison logic (ZIP method)
        correct_chars = 0
        for char_target, char_user in zip(target, user_input):
            if char_target == char_user:
                correct_chars += 1
        
        # 2. Stats Calculation
        total_possible = len(target)
        self.mistakes = total_possible - correct_chars
        accuracy = (correct_chars / total_possible) * 100
        
        time_spent_sec = 60 - self.time_left    
        time_spent_min = time_spent_sec / 60
        
        # WPM calculation (Standard: characters / 5 / minutes)
        wpm = (correct_chars / 5) / time_spent_min if time_spent_min > 0 else 0

        # 3. Final Pop-up
        result_msg = (f"Speed: {wpm:.2f} WPM\n"
                      f"Accuracy: {accuracy:.2f}%\n"
                      f"Mistakes: {self.mistakes}")
        
        messagebox.showinfo("Test results:", result_msg)
        self.reset()

    def reset(self):
        self.stop_timer()
        self.time_left = 60
        self.mistakes = 0
        self.timer_running = False
        self.target_text = random.choice(sentences)
        
        self.crono_label.configure(text=f"Time left: {self.time_left}s")
        self.label.configure(text=self.target_text)
        self.textbox.configure(state="normal")
        self.textbox.delete("1.0", "end")
        self.textbox.focus()

if __name__ == "__main__":
    app = TypingSpeedApp()
    app.mainloop()