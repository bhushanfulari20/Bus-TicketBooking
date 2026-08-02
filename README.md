# 🚌 Bus Ticket Booking

A simple, interactive bus ticket booking web app built with **Streamlit**. Users can fill in passenger and journey details, choose a bus type, and instantly generate a booking confirmation with a unique PNR number.

## ✨ Features

- Passenger detail form (name, age, gender, phone, email)
- Journey details with source/destination city selection
- Travel date picker (up to 90 days in advance)
- Multiple bus types with different fares:
  - Seater (Non-AC) — ₹400
  - Seater (AC) — ₹650
  - Sleeper (Non-AC) — ₹700
  - Sleeper (AC) — ₹950
- Seat count selection (up to 6 seats)
- Multiple payment mode options (UPI, Card, Net Banking)
- Form validation (name, phone number, source ≠ destination)
- Auto-generated unique PNR for each booking
- Booking confirmation summary
- Booking history table for the session

## 🛠️ Tech Stack

- [Python](https://www.python.org/)
- [Streamlit](https://streamlit.io/)

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher installed on your system

### Installation

1. Clone this repository
   ```bash
   git clone https://github.com/bhushanfulari20/Bus-TicketBooking.git
   cd Bus-TicketBooking
   ```

2. Install the dependencies
   ```bash
   pip install -r requirements.txt
   ```

### Running the App

```bash
python -m streamlit run bus_tecket.py
```

The app will open automatically in your browser at `http://localhost:8501`.

## 📁 Project Structure

```
Bus-TicketBooking/
├── bus_tecket.py       # Main application file
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## 📌 Notes

- Bookings are stored in Streamlit's session state, so booking history resets when the app restarts or the browser session ends.
- This is a demo/learning project — no real payments are processed.

## 🙋 Author

**Bhushan Fulari**
- GitHub: [@bhushanfulari20](https://github.com/bhushanfulari20)
-
