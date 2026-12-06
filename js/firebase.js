// Firebase Authentication (Google + Email/Password) & Firestore Archive Sync
// Uses official Firebase Web SDK v11 ESM modules directly (no build step required).
import { FIREBASE_CONFIG, isFirebaseConfigured } from './firebase-config.js';

const SDK_BASE = 'https://www.gstatic.com/firebasejs/11.1.0';

let initPromise = null;
let sdk = null; // { app, auth, db, mods: { authMod, fsMod } }
let currentUser = null;
let syncStatus = 'idle'; // 'idle' | 'syncing' | 'synced' | 'error'
let syncError = '';

const authListeners = new Set();
const statusListeners = new Set();
const pendingTimers = new Map();
let cloudSyncHook = null; // { getLocalAll, applyCloudSubject }
let unsubscribeSnapshot = null;

export function registerCloudSyncHook(hook) {
  cloudSyncHook = hook;
}

export function getCurrentUser() {
  return currentUser;
}

export function getSyncState() {
  return { status: syncStatus, error: syncError, configured: isFirebaseConfigured() };
}

function setSyncState(status, error = '') {
  syncStatus = status;
  syncError = error;
  statusListeners.forEach((fn) => fn(getSyncState()));
}

export function onAuthChange(fn) {
  authListeners.add(fn);
  fn(currentUser);
  return () => authListeners.delete(fn);
}

export function onSyncStatusChange(fn) {
  statusListeners.add(fn);
  fn(getSyncState());
  return () => statusListeners.delete(fn);
}

export async function initFirebase() {
  if (!isFirebaseConfigured()) return null;
  if (sdk) return sdk;
  if (!initPromise) {
    initPromise = (async () => {
      const [appMod, authMod, fsMod] = await Promise.all([
        import(`${SDK_BASE}/firebase-app.js`),
        import(`${SDK_BASE}/firebase-auth.js`),
        import(`${SDK_BASE}/firebase-firestore.js`),
      ]);
      const app = appMod.getApps().length ? appMod.getApp() : appMod.initializeApp(FIREBASE_CONFIG);
      const auth = authMod.getAuth(app);
      const db = fsMod.getFirestore(app);
      sdk = { app, auth, db, authMod, fsMod };

      authMod.onAuthStateChanged(auth, async (user) => {
        if (unsubscribeSnapshot) {
          unsubscribeSnapshot();
          unsubscribeSnapshot = null;
        }
        currentUser = user || null;
        authListeners.forEach((fn) => fn(currentUser));
        if (currentUser) {
          await syncOnSignIn(currentUser.uid);
          startRealtimeSync(currentUser.uid);
        } else {
          setSyncState('idle', '');
        }
      });

      return sdk;
    })().catch((err) => {
      initPromise = null;
      console.error('Firebase init failed:', err);
      throw err;
    });
  }
  return initPromise;
}

async function syncOnSignIn(uid) {
  if (!sdk || !cloudSyncHook) return;
  setSyncState('syncing', '');
  try {
    const { db, fsMod } = sdk;
    const colRef = fsMod.collection(db, 'users', uid, 'archive');
    const snap = await fsMod.getDocs(colRef);

    const cloudMap = new Map();
    snap.forEach((docSnap) => {
      cloudMap.set(docSnap.id, docSnap.data() || {});
    });

    const localAll = cloudSyncHook.getLocalAll();
    const allSubjects = new Set([...cloudMap.keys(), ...Object.keys(localAll)]);

    for (const sid of allSubjects) {
      const cloud = cloudMap.get(sid) || {};
      const local = localAll[sid] || { solved: [], favorites: [], solutions: {} };

      const mergedSolved = [...new Set([...(cloud.solved || []), ...(local.solved || [])])];
      const mergedFavs = [...new Set([...(cloud.favorites || []), ...(local.favorites || [])])];
      const mergedSols = { ...(local.solutions || {}), ...(cloud.solutions || {}) };

      // Apply merged data locally so UI updates immediately
      cloudSyncHook.applyMergedSubject(sid, {
        solved: mergedSolved,
        favorites: mergedFavs,
        solutions: mergedSols,
      });

      // Push to cloud if local had items not yet in cloud
      const cloudSolvedSet = new Set(cloud.solved || []);
      const cloudFavSet = new Set(cloud.favorites || []);
      const cloudSols = cloud.solutions || {};
      const needsUpload =
        mergedSolved.some((id) => !cloudSolvedSet.has(id)) ||
        mergedFavs.some((id) => !cloudFavSet.has(id)) ||
        Object.keys(mergedSols).some((id) => !(id in cloudSols));

      if (needsUpload && (mergedSolved.length || mergedFavs.length || Object.keys(mergedSols).length)) {
        await writeSubjectDoc(uid, sid, {
          solved: mergedSolved,
          favorites: mergedFavs,
          solutions: mergedSols,
        });
      }
    }

    setSyncState('synced', '');
  } catch (err) {
    console.error('Firestore sync on sign-in failed:', err);
    setSyncState('error', friendlyFirebaseError(err));
  }
}

async function writeSubjectDoc(uid, subjectId, payload) {
  if (!sdk || !uid || !subjectId) return;
  const { db, fsMod } = sdk;
  const ref = fsMod.doc(db, 'users', uid, 'archive', subjectId);
  await fsMod.setDoc(ref, {
    solved: Array.isArray(payload.solved) ? payload.solved : [],
    favorites: Array.isArray(payload.favorites) ? payload.favorites : [],
    solutions: payload.solutions && typeof payload.solutions === 'object' ? payload.solutions : {},
    updatedAt: fsMod.serverTimestamp(),
  }, { merge: true });
}

export function scheduleSubjectSync(subjectId, getPayloadFn) {
  if (!currentUser || !sdk) return;
  const uid = currentUser.uid;
  if (pendingTimers.has(subjectId)) clearTimeout(pendingTimers.get(subjectId));
  setSyncState('syncing', '');
  const timer = setTimeout(async () => {
    pendingTimers.delete(subjectId);
    try {
      await writeSubjectDoc(uid, subjectId, getPayloadFn());
      setSyncState('synced', '');
    } catch (err) {
      console.error(`Firestore sync failed for ${subjectId}:`, err);
      setSyncState('error', friendlyFirebaseError(err));
    }
  }, 150);
  pendingTimers.set(subjectId, timer);
}

function startRealtimeSync(uid) {
  if (!sdk || !cloudSyncHook) return;
  const { db, fsMod } = sdk;
  const colRef = fsMod.collection(db, 'users', uid, 'archive');
  unsubscribeSnapshot = fsMod.onSnapshot(colRef, (snap) => {
    if (snap.metadata.hasPendingWrites) return;
    snap.docChanges().forEach((change) => {
      if (change.type === 'added' || change.type === 'modified') {
        const d = change.doc.data() || {};
        cloudSyncHook.applyMergedSubject(change.doc.id, {
          solved: d.solved || [],
          favorites: d.favorites || [],
          solutions: d.solutions || {},
        });
      }
    });
    setSyncState('synced', '');
  }, (err) => {
    console.error('Realtime Firestore sync error:', err);
    setSyncState('error', friendlyFirebaseError(err));
  });
}

export async function signInWithGoogle() {
  const s = await ensureReady();
  const provider = new s.authMod.GoogleAuthProvider();
  return s.authMod.signInWithPopup(s.auth, provider);
}

export async function signInWithUsername(usernameOrEmail, password) {
  const s = await ensureReady();
  const raw = String(usernameOrEmail || '').trim();
  if (!raw) throw new Error('Please enter your username.');
  let email = raw;
  if (!raw.includes('@')) {
    const uname = raw.toLowerCase();
    const snap = await s.fsMod.getDoc(s.fsMod.doc(s.db, 'usernames', uname));
    if (!snap.exists()) {
      throw new Error('No account found with this username.');
    }
    email = snap.data().email;
  }
  return s.authMod.signInWithEmailAndPassword(s.auth, email, password);
}

export async function registerWithUsernameEmail(username, email, password) {
  const s = await ensureReady();
  const cleanUser = String(username || '').trim();
  const uname = cleanUser.toLowerCase();
  if (!/^[a-zA-Z0-9_.]{3,24}$/.test(cleanUser)) {
    throw new Error('Username must be 3–24 characters (letters, numbers, _ or . only).');
  }
  const unameRef = s.fsMod.doc(s.db, 'usernames', uname);
  const existing = await s.fsMod.getDoc(unameRef);
  if (existing.exists()) {
    throw new Error('This username is already taken. Please choose another.');
  }

  const cleanEmail = String(email || '').trim();
  const cred = await s.authMod.createUserWithEmailAndPassword(s.auth, cleanEmail, password);
  await s.authMod.updateProfile(cred.user, { displayName: cleanUser });
  await s.fsMod.setDoc(unameRef, {
    username: cleanUser,
    email: cleanEmail,
    uid: cred.user.uid,
    createdAt: s.fsMod.serverTimestamp(),
  });
  authListeners.forEach((fn) => fn(s.auth.currentUser));
  return cred;
}

export async function resetPassword(usernameOrEmail) {
  const s = await ensureReady();
  const raw = String(usernameOrEmail || '').trim();
  if (!raw) throw new Error('Enter your username or email first.');
  let email = raw;
  if (!raw.includes('@')) {
    const snap = await s.fsMod.getDoc(s.fsMod.doc(s.db, 'usernames', raw.toLowerCase()));
    if (!snap.exists()) {
      throw new Error('No account found with this username.');
    }
    email = snap.data().email;
  }
  return s.authMod.sendPasswordResetEmail(s.auth, email);
}

export async function signOutUser() {
  if (!sdk) return;
  return sdk.authMod.signOut(sdk.auth);
}

async function ensureReady() {
  if (!isFirebaseConfigured()) {
    throw new Error('Firebase is not configured yet. Add your Firebase config to js/firebase-config.js.');
  }
  const s = await initFirebase();
  if (!s) throw new Error('Unable to initialize Firebase.');
  return s;
}

export function friendlyFirebaseError(err) {
  const code = err && err.code ? err.code : '';
  const map = {
    'auth/invalid-email': 'Please enter a valid email address.',
    'auth/user-not-found': 'No account found with this email.',
    'auth/wrong-password': 'Incorrect password. Please try again.',
    'auth/invalid-credential': 'Invalid email or password.',
    'auth/email-already-in-use': 'An account with this email already exists.',
    'auth/weak-password': 'Password should be at least 6 characters.',
    'auth/popup-closed-by-user': 'Sign-in popup was closed before completing.',
    'auth/popup-blocked': 'Popup was blocked by your browser. Please allow popups and try again.',
    'auth/unauthorized-domain': 'This domain is not authorized in Firebase Console (Authentication → Settings → Authorized domains).',
    'auth/network-request-failed': 'Network error. Check your internet connection.',
    'permission-denied': 'Firestore permission denied. Make sure firestore.rules are deployed.',
  };
  return map[code] || (err && err.message) || 'Authentication failed. Please try again.';
}
