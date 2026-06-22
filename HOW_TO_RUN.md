# 🅿️ SmartPark – How to Run the Project

> **No tech knowledge needed!** Just follow the steps below exactly.

---

## ✅ Step 1: Install Python (One-time only)

1. Go to 👉 **https://www.python.org/downloads/**
2. Click the big yellow **"Download Python"** button
3. Run the installer
4. **⚠️ IMPORTANT:** On the first screen of the installer, tick the box that says **"Add Python to PATH"** before clicking Install

> If you already have Python installed, skip this step.

---

## 🚀 Step 2: Run the Project (Every time)

1. Open the project folder on your computer
2. Find the file called **`START.bat`**
3. **Double-click** `START.bat`

That's it! The program will:
- ✅ Set up everything automatically
- ✅ Install all required packages (first time only)
- ✅ Start the server
- ✅ Open the website in your browser

---

## 🌐 Step 3: Open the Website

After running `START.bat`, your browser should open automatically.

If it doesn't, open your browser manually and go to:

```
http://localhost:5001
```

---

## 🔐 Login Credentials

### 👤 Regular User (Student / Parking User)
| Field    | Value               |
|----------|---------------------|
| Email    | `user@smartpark.com`|
| Password | `user123`           |

### 🛡️ Admin (Parking Manager)
| Field    | Email               |
|----------|---------------------|
| Email    | `admin@smartpark.com`|
| Password | `admin123`           |

> You can also click the **"Guest Portal"** or **"Admin Portal"** buttons on the login page to auto-fill the credentials.

---

## 🗺️ What Can You Do?

### As a **User**:
| Feature | Description |
|---------|-------------|
| 📊 Dashboard | See how many slots are available/occupied |
| 🅿️ Book Slot | Book a parking slot for your vehicle |
| 🔍 Find Vehicle | Find where your vehicle is parked |
| 📋 Booking History | View all your past and current bookings |
| 🗺️ Slot View | See the full parking map layout |

### As an **Admin**:
| Feature | Description |
|---------|-------------|
| 📊 Dashboard | See total revenue, bookings, and statistics |
| ➕ Add Slot | Add new parking slots |
| 🔧 Manage Slots | Edit, block, or delete slots |
| 📡 Live Bookings | See all currently active bookings in real-time |
| 📋 Booking History | Complete history of all bookings |

---

## 💳 Payment Info

This project uses a **dummy (fake) payment system** for demonstration purposes.

When you click **"Confirm & Pay"**, a popup will appear asking if you want to pay.
- Click **OK** → Payment is approved ✅
- Click **Cancel** → Booking stays but payment is cancelled

> No real money is involved. This is just for demo.

---

## 🛑 How to Stop the Server

1. Go to the black **Command Prompt window** that opened when you ran `START.bat`
2. Press **`Ctrl + C`** on your keyboard
3. Close the window

---

## ❗ Troubleshooting

### Problem: "Python is not installed" even after installing Python
**Fix:** Re-install Python and make sure you check **"Add Python to PATH"** during installation.

### Problem: Browser doesn't open automatically
**Fix:** Open your browser manually and type: `http://localhost:5001/frontend/index.html`

### Problem: "Port already in use" error
**Fix:** Another program is using port 5001. Restart your computer and try again.

### Problem: Packages not installing
**Fix:** Make sure your internet connection is working, then double-click `START.bat` again.

### Problem: Login shows "Network Error"
**Fix:** The server is not running. Double-click `START.bat` first, then try logging in.

---

## 📁 Project Structure (For Reference)

```
Smart Parking & Tracking System/
│
├── START.bat          ← Double-click this to run the project!
├── HOW_TO_RUN.md      ← This file
│
├── backend/           ← Python server (Flask)
│   ├── app.py         ← Main server entry point
│   ├── database.py    ← In-memory data (slots, users, bookings)
│   ├── config.py      ← Settings (pricing, secret key)
│   ├── routes/        ← API endpoints (auth, user, admin, payment)
│   ├── models/        ← User and Admin classes
│   └── utils/         ← Helper functions and scheduler
│
└── frontend/          ← Website (HTML, CSS, JavaScript)
    ├── index.html     ← Login page
    ├── register.html  ← Registration page
    ├── user/          ← User dashboard pages
    ├── admin/         ← Admin dashboard pages
    ├── css/           ← Stylesheets
    └── js/            ← JavaScript logic
```

---

## ℹ️ Important Notes

- **Data resets every time you restart the server** — This is normal! The project stores data in memory (RAM), not a database file. So users, bookings, and slot changes are lost when the server stops.
- The **demo user** (`user@smartpark.com`) is always pre-loaded when the server starts.
- **Slot data** (all parking slots) is pre-loaded automatically each time.

---

*Made for College Project Demo | SmartPark System*
