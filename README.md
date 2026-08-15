# G · TRADE — Portfolio Optimizer

## Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
streamlit run app.py
```

### 3. Open browser
Goes to → http://localhost:8501

---

## Flow
1. **Splash** — G symbol animates (3 seconds)
2. **Login page** — Sign in OR Create account OR Google
3. **G splash again** — 2 seconds after login
4. **Dashboard** — Welcome screen with your name

## Files
```
app.py          → main entry, splash screen, router
auth.py         → login, signup, google signin
dashboard.py    → welcome dashboard
users.json      → auto-created when first user signs up
.streamlit/
  config.toml   → dark theme config
```

## Notes
- Passwords are hashed (SHA-256) — never stored as plain text
- Google sign-in is simulated — wire up Firebase for real OAuth
- `users.json` stores all accounts locally
