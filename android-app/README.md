# Orbit AI Android (Capacitor)
Setup on PC: install Node.js + Android Studio, then:
npm install
npx cap add android
npx cap sync android
npx cap open android
In Android Studio: Build > Generate Signed App Bundle (AAB) for Play Store. Keep keystore safe forever.
Permissions to add: CAMERA, RECORD_AUDIO, ACCESS_FINE_LOCATION (SOS), POST_NOTIFICATIONS.
