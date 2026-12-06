// Firebase Web App config (from Firebase Console -> Project Settings -> Your apps -> Web app).
export const FIREBASE_CONFIG = {
  apiKey: 'AIzaSyC6MI19Wz3V4GooJs8HD8wu0Kt8qmDOtqQ',
  authDomain: 'question-bank-archive.firebaseapp.com',
  projectId: 'question-bank-archive',
  storageBucket: 'question-bank-archive.firebasestorage.app',
  messagingSenderId: '309232463684',
  appId: '1:309232463684:web:96da0e019fcd5eb451f111',
  measurementId: 'G-CLP9GBRCG0',
};

export function isFirebaseConfigured() {
  return Boolean(
    FIREBASE_CONFIG &&
    FIREBASE_CONFIG.apiKey &&
    !FIREBASE_CONFIG.apiKey.startsWith('YOUR_') &&
    FIREBASE_CONFIG.projectId &&
    !FIREBASE_CONFIG.projectId.startsWith('YOUR_')
  );
}
