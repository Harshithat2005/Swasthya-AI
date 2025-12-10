#  Swasthya AI - Holistic Wellness Companion

A comprehensive, AI-powered wellness application that provides personalized recommendations for yoga, exercise, and ayurveda based on your unique health profile.

##  Key Features

###  Intelligent Recommendations
- **AI-Powered Plans**: Uses **Google Gemini 2.5 Flash** to generate custom wellness plans.
- **Condition-Aware**: Tailors recommendations specifically for conditions like **Diabetes**, **BP**, **PCOD**, and **Pregnancy**.
- **Rule-Based Fallback**: Robust fallback system ensures you always get safe advice even if the AI is unreachable.

###  Accessibility & Localization
- **Multi-Language Support**: Fully translated into **English, Hindi, Telugu, and Kannada**.
- **Text-to-Speech (TTS)**: Listen to your wellness plans and page headings in your selected language with a single click.
- **Audio Controls**: Floating audio button on every page.

###  Dashboard & Analytics
- **Community Insights**: Visual **statistical graph** showing the prevalence of health conditions among users.
- **Personal Stats**: Track your **Streaks**, **Total Sessions**, and **Longest Streak**.
- **History**: Detailed log of all your previous wellness sessions.

###  Wellness Chatbot
- **Context-Aware**: Chatbot remembers your profile (Age, Gender, Conditions) and your latest recommendation.
- **Empathetic Companion**: "Wellness Best Friend" persona that motivates and guides you.
- **Multi-lingual**: Chats with you in your selected language.

###  Secure & Personalized
- **User Authentication**: Secure Login/Signup with **Email OTP Verification**.
- **Profile Management**: Update your health metrics (Height, Weight, Conditions) anytime.
- **Data Privacy**: Personal data is stored securely in **MongoDB**.

##  Tech Stack

- **Frontend**: HTML5, CSS3 (Modern Design System), JavaScript (Vanilla)
- **Backend**: Python, Flask
- **Database**: MongoDB Atlas (Cloud)
- **AI Integration**: Google Generative AI (Gemini)
- **Visualization**: Chart.js
- **Audio**: Web Speech API

##  Installation & Setup

### Prerequisites
- Python 3.8+
- MongoDB Atlas Account (Connection String)
- Google Gemini API Key

### 1. Backend Setup
1.  Navigate to the backend directory:
    ```bash
    cd backend
    ```
2.  Install dependencies:
    ```bash
    pip install flask flask-cors pymongo google-generativeai
    ```
    *(Note: Ensure you have all required libraries installed)*

3.  Configure API Keys:
    - Open `app.py`.
    - Update `MONGODB_URI` with your connection string.
    - Update `GEMINI_API_KEY` with your API key.

4.  Run the server:
    ```bash
    python app.py
    ```
    *Server will start on `http://127.0.0.1:5001`*

### 2. Frontend Setup
1.  Navigate to the `frontend` folder.
2.  Open `index.html` in your web browser (or use Live Server).
3.  Ensure the frontend is configured to hit the correct backend URL (default is `http://127.0.0.1:5001`).

##  Project Structure

```
wellness-app/
├── backend/
│   ├── app.py                  # Main Flask Server
│   ├── recommender.py          # Rule-based Recommendation Engine
│   ├── ml/                     # ML Models (Optional)
│   └── datasets/               # Health datasets
│
├── frontend/
│   ├── index.html              # Landing Page
│   ├── dashboard.html          # Main User Dashboard
│   ├── recommendations.html    # AI Recommendation Interface
│   ├── js/
│   │   ├── language-manager.js # Audio & Translation Logic
│   │   ├── chatbot.js          # Chatbot Interface
│   │   └── notification_service.js
│   ├── styles/                 # CSS Design System
│   └── images/                 # Assistive Images
│
└── README.md                   # Project Documentation
```

##  Future Scope
- **Mobile App**: React Native version for iOS/Android.
- **Diet Plans**: Detailed nutrition planning based on caloric needs.
- **Wearable Integration**: Sync with FitBit/Apple Watch for real-time activity tracking.
- **Professional Consults**: Direct booking with Yoga instructors or Doctors.

##  License

This project is open-source and intended for educational & wellness purposes.

---


Developed as part of a Personal Project/College Project.
Harsha Barik & Team.