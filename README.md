# 🔐 Secure Password Generator (Python)

A professional and secure password generator built using Python.
This project generates strong, random passwords with customizable options such as length, digits, and special characters.

---

## 🚀 Features

* Generate **cryptographically secure passwords**
* Customize password length
* Option to include:

  * Digits (0–9)
  * Special characters (!, @, #, etc.)
* Ensures strong password composition
* Simple and clean Python implementation

---

## 🛠️ Tech Stack

* Python 3
* Built-in libraries:

  * `secrets` (for secure randomness)
  * `string`

---

## 📂 Project Structure

```
password-generator/
│── password_generator.py
│── README.md
```

---

## ▶️ How to Run

1. Clone the repository:

```
git clone https://github.com/your-username/password-generator.git
```

2. Navigate to the project folder:

```
cd password-generator
```

3. Run the program:

```
python password_generator.py
```

---

## 💻 Example Usage

```python
from password_generator import generate_password

print(generate_password(length=12))
```

### Example Output:

```
A9#kL2!xPq7@
```

---

## ⚡ Function Parameters

| Parameter   | Type | Description                | Default |
| ----------- | ---- | -------------------------- | ------- |
| length      | int  | Length of password         | 12      |
| use_digits  | bool | Include numbers            | True    |
| use_special | bool | Include special characters | True    |

---

## 🧠 Key Concept

This project uses Python's `secrets` module instead of `random` to ensure passwords are **secure and suitable for real-world applications**.

---

## 📌 Future Improvements

* Add GUI (Tkinter)
* Build a web version using FastAPI
* Add password strength checker
* Export passwords securely

---

## 👨‍💻 Author

Raj Shingavi

---

## ⭐ Contribute

Feel free to fork this repo and improve it. Pull requests are welcome!
