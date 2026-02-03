# 💰 AI-Based Multi-User Expense Tracker

[![Python](https://img.shields.io/badge/Python-3.10-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

## 📌 Project Overview

A **Python GUI-based Expense Tracker** that supports **multiple users**.  
It allows users to add, view, reset expenses, visualize category-wise spending with **charts**, and receive **AI-based spending advice**.  
Each user has their **own separate file**, ensuring privacy and personalized tracking.

---

## ✨ Features

- ✅ Multi-user login & registration
- ✅ Add, view, and reset expenses
- ✅ Track total spending
- ✅ Category-wise **pie charts**
- ✅ **AI spending advice** based on percentage spent per category
- ✅ Logout functionality to switch users
- ✅ Persistent CSV storage for each user

---

## 🛠️ Technologies Used

- Python 3.x  
- Tkinter (GUI)  
- CSV files (data storage)  
- Matplotlib (charts)  

---

## 📁 Folder Structure

expense_tracker/
├── expense_tracker_gui.py # Main GUI Python code
├── users.csv # User credentials
├── README.md # Project description


> ⚠️ The `expenses_<username>.csv` files are automatically created for each user after login and are **not included in GitHub**.

---

## 🚀 How to Run

1. Install Python 3.x from [python.org](https://www.python.org/)  
2. Install dependencies:

```bash
pip install matplotlib
```
3. Run the app:
```bash
python expense_tracker_gui.py
```

4. Login with default user:

   ```
   Username: admin
   Password: 1234
   ```
5. Or register a new user from the login screen
   
💡 How the AI Advice Works

** Calculates percentage of total spending per category

** Gives recommendations like:

** ⚠️ “You spend 60% on Food, try reducing it.”

** ✅ “Travel spending looks healthy (10%).”

** Works for each user independently  

👨‍💻 Future Enhancements

** Add password encryption for security

** Convert to web app with Flask or Streamlit

** Generate monthly expense reports automatically

** Integrate real AI models (like ChatGPT) for advanced advice

📄 License

** MIT License


