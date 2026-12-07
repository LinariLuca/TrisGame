# 🎮 Tic Tac Toe by Linari Luca

A simple, clean implementation of the classic **Tic Tac Toe** (Tris) with a window made with **Tkinter**, tuned for **macOS**.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/downloads/)

---

## 🧩 About the Project

Two players take turns clicking the cells; the window shows whose turn it is, highlights the winning line (or the whole board in a tie) and keeps a **score** for X, O and ties.

The special feature of this version is a **macOS workaround**:
> On macOS, Tkinter does not allow the background color of a single button to be changed.

So the winning cells are highlighted by coloring their **border** instead of their background.

---

## 🚀 Features

✅ Classic two-player game with the winning line highlighted
✅ Score counter that survives the *Restart* button
✅ Random starting player
✅ The rules (`game.py`) are separate from the window (`TicTacToe.py`) and covered by tests, including a test that drives the real window

---

## 📂 Project Structure

- **TicTacToe.py** – The Tkinter window: start the game from here
- **game.py** – The rules of the game (no graphics)
- **test_game.py** – Automated tests

---

## 💻 Requirements

- Python 3.8+ with Tkinter (included in the usual Python installations, no `pip install` needed)

---

## ⭐️ How to Run

1. Clone this repository: `git clone https://github.com/LinariLuca/TrisGame.git`
2. `cd TrisGame`
3. `python3 TicTacToe.py`
4. Click the cells and enjoy the game

To run the tests: `python3 -m unittest -v`

---

## 📌 Future work / possible improvements

1. Play against the computer
2. A "best of 3" mode

---

## 📬 Contact & Collaboration

For questions, suggestions, or collaborations on this or **other larger projects**, feel free to reach out:

📧 **luca.linari@gmail.com**
