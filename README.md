# Orbit AI — Many tools. One orbit.

## 🚀 Live Demo
https://tirthxoxo.github.io/orbit/

![Orbit AI premium landing](https://tirthxoxo.github.io/screenshots/orbit-ai.svg)

**Live demo:** https://tirthxoxo.github.io/orbit/ · **Launch app:** https://tirthxoxo.github.io/orbit/app.html

## About
Orbit AI is a multi-task impact AI agent by Tirth Darji. One chat does the work: say it, and Orbit picks the right tool. Premium dark glass landing page plus a matching premium app interface.

## Features
- 11 tools: Document, Letter, Photo Studio, Family Story, Khata Expense, Health Reminder, Study, Scam Shield, Silent SOS / Safe Walk, Mood City Explorer, AI Astrology + Life Planner
- Text-to-photo generation + passport/professional photo styles with watermarked download
- Voice talk mode: speak to Orbit, Orbit speaks back
- English default, with Hindi / Gujarati translate, copy and speak on every reply
- Refresh-safe: chat, open tool, theme, language and data restore
- Mobile-first, dark/light glass themes, no install needed in browser

## Stack
HTML · CSS · JavaScript · Python agent router · Pollinations image generation · Web Speech API · Capacitor (Android)

## How to install / run
### Use instantly (no install)
Open https://tirthxoxo.github.io/orbit/ and tap **Launch Orbit AI**. On phone: browser menu → Add to Home Screen for app-like use.

### Run locally
```bash
git clone https://github.com/tirthxoxo/orbit-ai.git
cd orbit-ai
python -m http.server 8000
# open http://localhost:8000
```

### Android app (in preparation for Play Store)
```bash
cd android-app
npm install
npx cap add android
npx cap sync
npx cap open android
# Build signed AAB in Android Studio
```
Package ID: `com.tirthdarji.orbitai` · Privacy policy: https://tirthxoxo.github.io/orbit/privacy.html

## Author
Tirth Darji — [github.com/tirthxoxo](https://github.com/tirthxoxo) · https://tirthxoxo.github.io
© 2026 Darji Tirthkumar Ketankumar

## Languages & architecture
- **HTML/CSS/JavaScript** — premium landing + app frontend (live)
- **Python** — `backend/server.py` real API: intent router, scam check, letter generator, khata CRUD
- **SQL (SQLite)** — `backend/schema.sql` khata + reminders tables
- **TypeScript** — `src/api-client.ts` typed client with graceful offline fallback
- **Kotlin** — Android Capacitor app (`android-app/`)

### Run backend
```bash
python3 backend/server.py        # http://localhost:8000/health
cd backend && python3 -m unittest test_backend -v
```
