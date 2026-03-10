# ⌨️ Modern Typing Speed Tester

A high-performance desktop application built with Python to measure typing speed (WPM) and accuracy in real-time. This project focuses on event-driven programming and precise timing logic.

## 🚀 Key Features

* **Real-time Event Binding:** Starts the timer automatically upon the first keypress.
* **Intelligent Completion:** Detects when the user finishes the text and stops the timer instantly.
* **Professional Metrics:** * **WPM (Words Per Minute):** Calculated using the standard (chars/5)/min formula.
    * **Accuracy:** Percentage-based scoring mapped against the entire target text.
    * **Error Tracking:** Counts missed or incorrect characters.
* **Modern UI:** Sleek Dark Mode interface using `CustomTkinter`.

## 🛠️ Technical Implementation

* **Logic:** Uses Python's `zip()` function for efficient, memory-safe string comparison.
* **Asynchronous Timing:** Implements non-blocking recursive calls with `self.after` to keep the UI responsive.
* **Modular Data:** Sentences are stored in a separate module for easy scalability.
