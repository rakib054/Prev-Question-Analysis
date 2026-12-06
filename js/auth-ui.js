// Header Account Button & Login/Register Modal UI
import { h } from './util.js';
import {
  initFirebase,
  onAuthChange,
  onSyncStatusChange,
  signInWithGoogle,
  signInWithUsername,
  registerWithUsernameEmail,
  resetPassword,
  signOutUser,
  friendlyFirebaseError,
} from './firebase.js?v=6';
import { isFirebaseConfigured } from './firebase-config.js';

let modalEl = null;
let mode = 'login'; // 'login' | 'register'
let currentUser = null;
let syncState = { status: 'idle', error: '', configured: isFirebaseConfigured() };

export function mountAuthUI() {
  const nav = document.querySelector('.header-nav');
  if (!nav) return;

  const authBtn = h('button', {
    type: 'button',
    class: 'auth-btn',
    'aria-label': 'Account & Cloud Sync',
    onclick: () => openAuthModal(),
  });
  nav.append(authBtn);

  function renderHeaderBtn() {
    if (currentUser) {
      const label = currentUser.displayName || currentUser.email || 'Account';
      const initial = label.charAt(0).toUpperCase();
      authBtn.classList.add('signed-in');
      authBtn.replaceChildren(
        currentUser.photoURL
          ? h('img', { class: 'auth-avatar', src: currentUser.photoURL, alt: '', referrerpolicy: 'no-referrer' })
          : h('span', { class: 'auth-avatar-fallback', 'aria-hidden': 'true' }, initial),
        h('span', { class: 'auth-label' }, label.split('@')[0]),
        syncState.status === 'syncing'
          ? h('span', { class: 'sync-dot syncing', title: 'Syncing...' })
          : syncState.status === 'error'
            ? h('span', { class: 'sync-dot error', title: syncState.error || 'Sync error' })
            : h('span', { class: 'sync-dot synced', title: 'Synced to Firebase' })
      );
    } else {
      authBtn.classList.remove('signed-in');
      authBtn.replaceChildren(
        h('span', { class: 'auth-icon', 'aria-hidden': 'true' }, '👤'),
        h('span', { class: 'auth-label' }, 'Sign in')
      );
    }
  }

  onAuthChange((user) => {
    currentUser = user;
    renderHeaderBtn();
    if (modalEl && !modalEl.hidden) renderModalBody();
  });

  onSyncStatusChange((st) => {
    syncState = st;
    renderHeaderBtn();
    if (modalEl && !modalEl.hidden) renderModalBody();
  });

  // Initialize Firebase silently in background if configured
  initFirebase().catch(() => {});
}

export function openAuthModal(initialMode = 'login') {
  mode = initialMode;
  if (!modalEl) {
    modalEl = h('div', {
      class: 'auth-modal-backdrop',
      hidden: true,
      role: 'dialog',
      'aria-modal': 'true',
      'aria-labelledby': 'auth-modal-title',
      onclick: (e) => {
        if (e.target === modalEl) closeAuthModal();
      },
    });
    document.body.append(modalEl);
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && modalEl && !modalEl.hidden) closeAuthModal();
    });
  }
  renderModalBody();
  modalEl.hidden = false;
}

export function closeAuthModal() {
  if (modalEl) modalEl.hidden = true;
}

function renderModalBody() {
  if (!modalEl) return;

  const closeBtn = h('button', {
    type: 'button',
    class: 'auth-close',
    'aria-label': 'Close',
    onclick: closeAuthModal,
  }, '✕');

  if (currentUser) {
    const syncText = syncState.status === 'syncing'
      ? 'Syncing your archive…'
      : syncState.status === 'error'
        ? `Sync issue: ${syncState.error}`
        : 'All solved questions, favorites & custom solutions are synced to Firebase.';

    const card = h('div', { class: 'auth-modal' },
      h('div', { class: 'auth-modal-head' },
        h('h2', { id: 'auth-modal-title' }, 'Cloud Sync Account'),
        closeBtn),
      h('div', { class: 'auth-user-box' },
        currentUser.photoURL
          ? h('img', { class: 'auth-user-photo', src: currentUser.photoURL, alt: '', referrerpolicy: 'no-referrer' })
          : h('div', { class: 'auth-user-initial' }, (currentUser.displayName || currentUser.email || 'U').charAt(0).toUpperCase()),
        h('div', { class: 'auth-user-info' },
          currentUser.displayName ? h('strong', null, currentUser.displayName) : null,
          h('span', { class: 'muted' }, currentUser.email || ''))),
      h('p', { class: 'auth-sync-note ' + (syncState.status === 'error' ? 'is-err' : '') }, syncText),
      h('div', { class: 'auth-modal-actions' },
        h('button', {
          type: 'button',
          class: 'btn',
          onclick: async () => {
            await signOutUser();
            closeAuthModal();
          },
        }, 'Sign out'),
        h('button', { type: 'button', class: 'btn primary', onclick: closeAuthModal }, 'Done')));

    modalEl.replaceChildren(card);
    return;
  }

  const msgEl = h('p', { class: 'auth-msg', hidden: true });
  const setMsg = (text, isError = true) => {
    msgEl.textContent = text;
    msgEl.className = 'auth-msg ' + (isError ? 'is-err' : 'is-ok');
    msgEl.hidden = !text;
  };

  const configWarn = !isFirebaseConfigured()
    ? h('div', { class: 'auth-config-warn' },
        h('strong', null, 'Setup needed: '),
        'Add your Firebase Web App config in ',
        h('code', null, 'js/firebase-config.js'),
        ' to enable login & cloud sync.')
    : null;

  const tabLogin = h('button', {
    type: 'button',
    class: 'auth-tab' + (mode === 'login' ? ' active' : ''),
    onclick: () => { mode = 'login'; renderModalBody(); },
  }, 'Sign In');

  const tabReg = h('button', {
    type: 'button',
    class: 'auth-tab' + (mode === 'register' ? ' active' : ''),
    onclick: () => { mode = 'register'; renderModalBody(); },
  }, 'Register');

  const usernameInput = h('input', {
    type: 'text',
    class: 'auth-input',
    placeholder: mode === 'register' ? 'Username (3–24 chars: letters, numbers, _ .)' : 'Username',
    required: true,
    autocomplete: 'username',
  });
  const emailInput = h('input', {
    type: 'email',
    class: 'auth-input',
    placeholder: 'Email address',
    required: mode === 'register',
    autocomplete: 'email',
  });
  const passInput = h('input', {
    type: 'password',
    class: 'auth-input',
    placeholder: mode === 'register' ? 'Password (min 6 characters)' : 'Password',
    required: true,
    autocomplete: mode === 'register' ? 'new-password' : 'current-password',
  });

  const submitBtn = h('button', { type: 'submit', class: 'btn primary auth-submit' },
    mode === 'register' ? 'Create Account' : 'Sign In');

  const googleBtn = h('button', {
    type: 'button',
    class: 'btn auth-google-btn',
    onclick: async () => {
      setMsg('');
      googleBtn.disabled = true;
      try {
        await signInWithGoogle();
        closeAuthModal();
      } catch (err) {
        setMsg(friendlyFirebaseError(err), true);
      } finally {
        googleBtn.disabled = false;
      }
    },
  },
  h('span', {
    class: 'google-icon',
    'aria-hidden': 'true',
    html: '<svg width="18" height="18" viewBox="0 0 24 24"><path fill="#EA4335" d="M12 5c1.6 0 3 .6 4.1 1.6l3.1-3.1C17.3 1.7 14.8 1 12 1 7.4 1 3.5 3.6 1.6 7.4l3.6 2.8C6.1 7.2 8.8 5 12 5z"/><path fill="#4285F4" d="M23.5 12.3c0-.8-.1-1.6-.2-2.3H12v4.5h6.5c-.3 1.5-1.1 2.8-2.4 3.6l3.7 2.9c2.2-2 3.7-5 3.7-8.7z"/><path fill="#FBBC05" d="M5.2 14.8c-.2-.8-.4-1.6-.4-2.5s.2-1.7.4-2.5L1.6 7C.6 9 0 11.2 0 13.5s.6 4.5 1.6 6.5l3.6-2.8z"/><path fill="#34A853" d="M12 24c3.2 0 6-1.1 8-3l-3.7-2.9c-1.1.7-2.5 1.2-4.3 1.2-3.2 0-5.9-2.2-6.8-5.1L1.6 17c1.9 3.9 5.8 7 10.4 7z"/></svg>',
  }),
  'Continue with Google');

  const forgotBtn = mode === 'login'
    ? h('button', {
        type: 'button',
        class: 'auth-forgot',
        onclick: async () => {
          const userVal = usernameInput.value.trim();
          if (!userVal) { setMsg('Enter your username first to reset your password.', true); return; }
          try {
            await resetPassword(userVal);
            setMsg('Password reset email sent! Check your inbox.', false);
          } catch (err) {
            setMsg(friendlyFirebaseError(err), true);
          }
        },
      }, 'Forgot password?')
    : null;

  const form = h('form', {
    class: 'auth-form',
    onsubmit: async (e) => {
      e.preventDefault();
      setMsg('');
      submitBtn.disabled = true;
      try {
        if (mode === 'register') {
          await registerWithUsernameEmail(usernameInput.value, emailInput.value, passInput.value);
        } else {
          await signInWithUsername(usernameInput.value, passInput.value);
        }
        closeAuthModal();
      } catch (err) {
        setMsg(friendlyFirebaseError(err), true);
      } finally {
        submitBtn.disabled = false;
      }
    },
  },
  usernameInput,
  mode === 'register' ? emailInput : null,
  passInput,
  forgotBtn,
  submitBtn);

  const card = h('div', { class: 'auth-modal' },
    h('div', { class: 'auth-modal-head' },
      h('h2', { id: 'auth-modal-title' }, mode === 'register' ? 'Create Account' : 'Sign In to Sync Archive'),
      closeBtn),
    h('p', { class: 'auth-sub muted' }, 'Save your solved questions, favorites & custom solutions to Firebase across devices.'),
    configWarn,
    googleBtn,
    h('div', { class: 'auth-divider' }, h('span', null, 'or')),
    h('div', { class: 'auth-tabs' }, tabLogin, tabReg),
    form,
    msgEl);

  modalEl.replaceChildren(card);
}
