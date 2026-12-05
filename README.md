# 🏡 HomeValue AI – Smart House Price Prediction & Home Design Planner

An AI-powered web application that helps users explore house price predictions, plan construction budgets, and discover interior design ideas based on their preferences and budget.

## ✨ Features

### 🏠 House Price Prediction
- Predict estimated house prices using property details.
- Explore property-related information.
- Get an indicative estimate to support decision-making.

### 💰 Smart Budget Planning
- Plan a budget for new home construction.
- View category-wise budget allocation.
- Explore commonly used construction materials.
- Understand estimated expenses for different construction activities.

### 🎨 Home Design & Renovation
- Explore design references for different rooms.
- Browse Traditional, Modern, Minimalist, and Luxury styles.
- View multiple design inspirations for bedrooms, kitchens, living rooms, bathrooms, and more.
- Plan renovation based on your selected budget.

### 👤 Customer Features
- Browse the website as a guest.
- Register and log in using email and password.
- Submit property and renovation enquiries.
- View enquiry history when logged in.

### 🔐 Admin Dashboard
- Secure admin login.
- View customer enquiries and contact details.
- Track enquiry status.
- Manage enquiries through the dashboard.

## 🛠️ Technologies Used

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python, Flask
- **Database:** SQLite
- **Authentication:** Flask sessions, Authlib (Google OAuth setup required)
- **Machine Learning:** Python, Scikit-learn (model asset included)

## 📁 Project Structure

```text
HomeValue_AI/
│
├── app.py
├── requirements.txt
├── README.md
├── .env.example
├── house_price_model.pkl
├── house_price_predictions.csv
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── result.html
│   ├── gallery.html
│   ├── auth.html
│   ├── admin.html
│   ├── admin_login.html
│   ├── my_enquiries.html
│   ├── contact.html
│   └── about.html
│
└── static/
    ├── style.css
    └── script.js
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/devisaipriya-06/HomeValue-prediction.git
```

### 2. Open the Project Folder

```bash
cd HomeValue-prediction
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000
```

## 🔑 Admin Dashboard

Open:

```text
http://127.0.0.1:5000/admin/login
```

Use the locally configured admin credentials. Change the default credentials before deployment.

## 🔗 Google Login Setup

Google sign-in requires OAuth credentials from Google Cloud Console.

Configure these environment variables:

```powershell
$env:GOOGLE_CLIENT_ID="your-google-client-id"
$env:GOOGLE_CLIENT_SECRET="your-google-client-secret"
```

Configure the authorized redirect URI:

```text
http://127.0.0.1:5000/login/google/callback
```

## 📌 Important Notes

- Construction and renovation budgets are indicative planning estimates, not confirmed contractor quotations.
- Actual material quantities and costs depend on property dimensions, location, design, and current supplier rates.
- Property price estimates should be verified against local market data and professional assessments.
- Google login works only after OAuth credentials are configured.

## 🚀 Future Enhancements

- Live property market data integration.
- More detailed material quantity and cost estimation.
- Advanced AI-based interior design recommendations.
- Online consultation and booking features.
- Deployment to a cloud hosting platform.

## 👩‍💻 Developer

**Varada Devi Sai Priya**

B.Tech – Computer Science and Engineering

GitHub: [devisaipriya-06](https://github.com/devisaipriya-06)
