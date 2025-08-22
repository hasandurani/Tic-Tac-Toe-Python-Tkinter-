# 🎮 Tic Tac Toe (Python Tkinter)

## 📌 Project Description
This is a simple **Tic Tac Toe Game** built using **Python (Tkinter)**.  
It is a two-player game where one player uses **❌ (Cross)** and the other uses **⭕️ (Circle)**.  
The game ends when:

- A player wins (3 same symbols in a row, column, or diagonal)  
- Or, if all cells are filled and no one wins → **Draw**

---

## ⚙️ Features
- Graphical User Interface (GUI) made with **Tkinter**  
- Two-player mode (**❌ vs ⭕️**)  
- Disables a button after click (no overwriting moves)  
- Automatically checks for **Winner** or **Draw**  
- Displays result using **MessageBox**  
- Game closes after the result  

---

## 📜 Code Explanation (Short Overview)
- **Tkinter** → Used for GUI (Buttons, Window, MessageBox)  
- **Class `TicTacToe`** → Contains the whole game logic  
- **`__init__()`** → Initializes the game window, creates 3x3 buttons  
- **`btn_click()`** → Handles button click, places ❌ or ⭕️, disables button, and switches turn  
- **`check_win()`** → Checks rows, columns, and diagonals for winner or draw  
- **MessageBox** → Shows the result (Winner / Draw)  

---

## 👨‍💻 Author
**Muhammad Hassan Khan**  
- GitHub: [HASAN KHAN](https://github.com/hasandurani)  
- Email: hasanniazi376@gmail.com
