# AngelBot Auth Service

This is a minimal OAuth callback service for integrating with Angel One SmartAPI.

## 🚀 Purpose

This service handles:

* Receiving OAuth `auth_code` from Angel One login
* Storing it temporarily
* Making it accessible to a private trading bot

## 🔐 Security Design


* No credentials are stored
* Only short-lived `auth_code` is captured

## 🔁 Flow

1. User logs in via Angel One
2. Redirects to:

   ```
   /callback?code=AUTH_CODE
   ```
3. Service stores the auth code
4. Bot fetches it via:

   ```
   /get-auth-code
   ```

## 🌐 Deployment (Render)

* Create a **Web Service**
* Build command:

  ```
  pip install -r requirements.txt
  ```
* Start command:

  ```
  gunicorn app:app
  ```

## 🔗 Example Redirect URL

```
https://your-app-name.onrender.com/callback
```

## ⚠️ Notes

* Auth code expires quickly (~1–2 minutes)
* Bot should consume it immediately

## 🧠 Architecture

```
Angel One → Render (this service) → Private Trading Bot
```

## 👨‍💻 Author

RAJ
