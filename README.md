# 📱 Phone Number Locator

A Python-based Phone Number Locator that extracts geographical location, carrier information, and timezone details from a given phone number using the `phonenumbers` library.

This project validates the phone number and displays structured telecom metadata in an easy-to-read format.

---

## 🚀 Features

- ✅ Phone number validation
- 🌍 Detects geographical location (region)
- 📡 Identifies carrier / service provider
- 🕒 Displays associated time zones
- 📞 Formats number in international format
- ❌ Handles invalid numbers gracefully
- ⚠️ Exception handling implemented

---

## 🛠️ Technologies Used

- Python 3.x
- phonenumbers library

---

## 📦 Installation

### 1️⃣ Clone the Repository
git clone https://github.com/AJITH19233/Phone_Number-Locator.git
cd Phone_Number-Locator

2️⃣ Install Required Package
pip install phonenumbers
Or if using requirements file:
pip install -r requirements.txt

▶️ How to Run
python main.py
Then enter a phone number including country code.
Example:
+1 415 555 2671
📊 Sample Output
Phone Number Tracker
Enter a phone number with country code (e.g., +1 415 555 2671)
--- Phone Number Information ---
Number: +1 415-555-2671
Valid: Yes
Location: California
Carrier: AT&T
Timezones: America/Los_Angeles
--------------------------------
🧠 How It Works
Takes phone number input from user.
Parses number using phonenumbers.parse().
Validates using is_valid_number().
Extracts:
Location using geocoder
Carrier using carrier
Timezone using timezone
Displays formatted result.

⚠️ Important Notes
This tool does NOT provide real-time GPS tracking.
It only shows telecom registration metadata.
A country code is required for accurate detection.

📂 Project Structure
Phone_Number-Locator/
├── main.py
├── requirements.txt
└── README.md

💡 Future Improvements
Add GUI using Tkinter
Convert into Flask Web Application
Add REST API support
Store search history in database
Add logging system

Deploy as web tool

