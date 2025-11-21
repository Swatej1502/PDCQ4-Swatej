# 🟦 Flask Google OAuth + Pattern Generator

A lightweight Flask project demonstrating **Google OAuth login** and a **user-input-based pattern generator**, fully integrated with HTML, CSS, and Jinja templates.

---

## 🔹 Phase 1 – Google OAuth Authentication

This project implements Google OAuth using the **Authlib** library.  
OAuth (Open Authorization) allows users to log in securely using their Google account without exposing their password. Google handles identity verification and returns authorized profile data like name, email, and profile picture.

### ✔ Steps Followed

1. **Created a virtual environment** and installed required packages:
 ```
   - flask  
   - authlib  
   - requests  
   - python-dotenv  
```
2.  **Created a virtual environment** using ``` python -m venv formulaqenv ```
3. **Created a project in Google Cloud Console** (console.cloud.google.com) with the name `oAuthClient`.  
   Generated **Client ID** and **Client Secret** by providing:
   - Authorized redirect URL: `http://127.0.0.1:5000/authorize`  
   - Local URL: `http://127.0.0.1:5000/`

4. **Enabled access** to basic profile data such as name, email, and profile picture.

5. **Created a homepage route** that calculates the current time and sends the data to `index.html` using `render_template`.

6. **Handled user authorization** using Authlib.  
   Once logged in, the app receives user info and displays it on the UI.

7. **Added a sign-out button**, which clears the session and updates the time display after logout.

8. Used **dotenv** to store the Client ID and Client Secret inside a `.env` file.  
   The `.env` file is added to `.gitignore` to prevent exposing sensitive keys.

---

## 🔹 Phase 2 – Pattern Generator (Visible After Login)

After successful login, an **input box** appears where users can enter a number between **1 and 100**.  
Using a POST method in the homepage route, the value is used to generate a **diamond-shaped character pattern**.

### ✔ Pattern Logic (What I Understood)

1. The pattern uses characters from the string:  
   **"FORMULAQSOLUTIONS"**

2. A **diamond pattern** is printed based on the number of lines `N`.

3. If `N` is **even**, we generate a diamond of **N + 1** lines.  
   If `N` is **odd**, we use `N` directly.

4. The diamond can be split into four edges:
   - Top → Middle (Left)  
   - Middle → Bottom (Left)  
   - Bottom → Middle (Right)  
   - Top → Middle (Right)

5. For the **first three edges**, letters are assigned **sequentially** from the string.

6. For the **top-right edge**, letters are taken by **skipping two characters** each time (e.g., F → M → A → ...).

7. The string repeats **circularly** until the full diamond is generated.

8. For the **middle lines**:
   - Even lines → filled with dashes (`-`)  
   - Odd lines → filled with letters starting from an index based on the line number  
     (Example: line 3 starts from the 3rd letter "L", producing LAQSO...)

---

## 🔹 Example Pattern (Input: 5)
```
  F
 O-M
RMULA
 M-L
  U
```

### Explanation:

- The first line always begins with **F**
- .If we see the edges only the first three edges are sequential as explained above
```
  F
 O
R
 M  L
  U
```
- The top right edge contain letters in sequence by skipping 2 at a time
```
  F
   M
    A
```
- The even lines are filled with dashes and odd lines are filled with letters starting at the line number

 R MUL A (This is third line and M is the Third element in that string so filled with MUL)

# Project Structure
```
/project
│── app.py
│── requirements.txt
│── .env
│── /templates
│     └── index.html

```
#🚀 How to Run the Project

- Clone the repository

- Create and activate a virtual environment

#Install dependencies:
```

 pip install -r requirements.txt

```
- Add your Google OAuth keys to the .env file

- Run the Flask application:
```
Python app.py
```

Open in browser:
```
http://127.0.0.1:5000
```

 
