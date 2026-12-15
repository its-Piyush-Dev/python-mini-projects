# python-mini-projects
Collection of Python scripts and small projects, with each project in its own folder.

# 🛡️ Spam Comment Detector

A lightweight Python CLI tool that scans user comments for common spam, phishing, and self-promotion phrases in real time.

---

## ✨ Features
- **Case-Insensitive Detection:** Automatically normalizes input so variations like `BUY NOW` or `Click Here` are still caught.
- **Fast Keyword Lookup:** Uses a Python `set` to check comments against multiple spam triggers efficiently.
- **Real-World Coverage:** Detects classic practice-set triggers alongside common social media, crypto, and phishing keywords.

---

## 🔍 Detected Keywords
| Category | Example Triggers |
| :--- | :--- |
| **Classic / Practice** | `make a lot of money`, `buy now`, `subscribe this`, `click this` |
| **Links & Engagement** | `click here`, `link in bio`, `check my bio`, `dm me`, `sub4sub` |
| **Scams & Giveaways** | `work from home`, `passive income`, `free gift`, `claim your prize`, `you won`, `crypto giveaway`, `100% free` |
| **Urgency** | `limited time offer`, `act now` |

---

## 🚀 How to Run
1. Make sure Python 3 is installed on your system.
2. Run the script from your terminal:
   ```bash
   python spamdetection.py
