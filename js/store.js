// "Solved", "Favorites" and "Solution" state, stored per subject in localStorage and synced to Firebase when signed in. Fails quietly if storage is blocked.
import { STORAGE_PREFIX } from './config.js';
import { registerCloudSyncHook, scheduleSubjectSync } from './firebase.js?v=3';

const memory = new Map(); // fallback when localStorage is unavailable
const listeners = new Set();

const favMemory = new Map();
const favListeners = new Set();

const solMemory = new Map();
const solListeners = new Set();

function key(subjectId) {
  return `${STORAGE_PREFIX}solved:${subjectId}`;
}

function favKey(subjectId) {
  return `${STORAGE_PREFIX}favorites:${subjectId}`;
}

function solKey(subjectId) {
  return `${STORAGE_PREFIX}solutions:${subjectId}`;
}

function load(subjectId) {
  if (memory.has(subjectId)) return memory.get(subjectId);
  let set = new Set();
  try {
    const raw = localStorage.getItem(key(subjectId));
    if (raw) set = new Set(JSON.parse(raw));
  } catch (e) { /* storage blocked or corrupt: start empty */ }
  memory.set(subjectId, set);
  return set;
}

export function isSolved(subjectId, qid) {
  return load(subjectId).has(qid);
}

export function solvedCount(subjectId, ids) {
  const s = load(subjectId);
  let n = 0;
  for (const id of ids) if (s.has(id)) n++;
  return n;
}

export function setSolved(subjectId, qid, value) {
  const set = load(subjectId);
  if (value) set.add(qid); else set.delete(qid);
  try {
    localStorage.setItem(key(subjectId), JSON.stringify([...set]));
  } catch (e) { /* ignore */ }
  listeners.forEach((fn) => fn(subjectId, qid, value));
  scheduleSubjectSync(subjectId, () => getSubjectPayload(subjectId));
}

export function onSolvedChange(fn) {
  listeners.add(fn);
  return () => listeners.delete(fn);
}

// ---- Solutions -------------------------------------------------------------

function loadSolutions(subjectId) {
  if (solMemory.has(subjectId)) return solMemory.get(subjectId);
  let dict = {};
  try {
    const raw = localStorage.getItem(solKey(subjectId));
    if (raw) dict = JSON.parse(raw) || {};
  } catch (e) { /* ignore */ }
  solMemory.set(subjectId, dict);
  return dict;
}

export function getSolution(subjectId, q) {
  const dict = loadSolutions(subjectId);
  const qid = typeof q === 'string' ? q : (q?.id || '');
  if (qid && qid in dict) return dict[qid];
  if (typeof q === 'object' && q?.solution) return q.solution;
  return '';
}

export function hasSolution(subjectId, q) {
  const sol = getSolution(subjectId, q);
  return !!(sol && String(sol).trim().length > 0);
}

export function setSolution(subjectId, qid, text) {
  const dict = loadSolutions(subjectId);
  const val = String(text ?? '').trim();
  if (val) {
    dict[qid] = String(text);
  } else {
    delete dict[qid];
  }
  try {
    localStorage.setItem(solKey(subjectId), JSON.stringify(dict));
  } catch (e) { /* ignore */ }
  solListeners.forEach((fn) => fn(subjectId, qid, val));
  scheduleSubjectSync(subjectId, () => getSubjectPayload(subjectId));
}

export function deleteSolution(subjectId, qid) {
  setSolution(subjectId, qid, '');
}

export function onSolutionChange(fn) {
  solListeners.add(fn);
  return () => solListeners.delete(fn);
}

export function solutionCount(subjectId, questions) {
  let count = 0;
  for (const q of questions) {
    if (hasSolution(subjectId, q)) count++;
  }
  return count;
}

// ---- Favorites / Saved Questions -------------------------------------------

function loadFavorites(subjectId) {
  if (favMemory.has(subjectId)) return favMemory.get(subjectId);
  let set = new Set();
  try {
    const raw = localStorage.getItem(favKey(subjectId));
    if (raw) set = new Set(JSON.parse(raw));
  } catch (e) { /* ignore */ }
  favMemory.set(subjectId, set);
  return set;
}

export function isFavorite(subjectId, qid) {
  return loadFavorites(subjectId).has(qid);
}

export function setFavorite(subjectId, qid, value) {
  const set = loadFavorites(subjectId);
  if (value) set.add(qid); else set.delete(qid);
  try {
    localStorage.setItem(favKey(subjectId), JSON.stringify([...set]));
  } catch (e) { /* ignore */ }
  favListeners.forEach((fn) => fn(subjectId, qid, value));
  scheduleSubjectSync(subjectId, () => getSubjectPayload(subjectId));
}

export function toggleFavorite(subjectId, qid) {
  const current = isFavorite(subjectId, qid);
  setFavorite(subjectId, qid, !current);
  return !current;
}

export function favoriteCount(subjectId, questionsOrIds) {
  const set = loadFavorites(subjectId);
  if (!questionsOrIds) return set.size;
  let count = 0;
  for (const item of questionsOrIds) {
    const id = typeof item === 'string' ? item : item.id;
    if (set.has(id)) count++;
  }
  return count;
}

export function onFavoriteChange(fn) {
  favListeners.add(fn);
  return () => favListeners.delete(fn);
}

export function getFavoriteIds(subjectId) {
  return [...loadFavorites(subjectId)];
}

// ---- Storage Health & Backup / Restore -------------------------------------

export function isStorageAvailable() {
  try {
    const test = '__qbank_storage_test__';
    localStorage.setItem(test, test);
    localStorage.removeItem(test);
    return true;
  } catch (e) {
    return false;
  }
}

export function exportBackup() {
  const data = {
    version: 1,
    exportedAt: new Date().toISOString(),
    solved: {},
    favorites: {},
    solutions: {},
  };
  try {
    for (let i = 0; i < localStorage.length; i++) {
      const k = localStorage.key(i);
      if (!k || !k.startsWith(STORAGE_PREFIX)) continue;
      const subKey = k.slice(STORAGE_PREFIX.length);
      const [type, subjectId] = subKey.split(':');
      if (!subjectId) continue;
      const raw = localStorage.getItem(k);
      if (!raw) continue;
      try {
        const val = JSON.parse(raw);
        if (type === 'solved') data.solved[subjectId] = val;
        else if (type === 'favorites') data.favorites[subjectId] = val;
        else if (type === 'solutions') data.solutions[subjectId] = val;
      } catch (e) { /* ignore corrupt */ }
    }
  } catch (e) { /* ignore */ }
  return data;
}

export function importBackup(data) {
  if (!data || typeof data !== 'object') throw new Error('Invalid backup file');
  if (data.solved && typeof data.solved === 'object') {
    for (const [sid, list] of Object.entries(data.solved)) {
      if (Array.isArray(list)) {
        try {
          localStorage.setItem(key(sid), JSON.stringify(list));
        } catch (e) { /* ignore */ }
        memory.set(sid, new Set(list));
      }
    }
  }
  if (data.favorites && typeof data.favorites === 'object') {
    for (const [sid, list] of Object.entries(data.favorites)) {
      if (Array.isArray(list)) {
        try {
          localStorage.setItem(favKey(sid), JSON.stringify(list));
        } catch (e) { /* ignore */ }
        favMemory.set(sid, new Set(list));
      }
    }
  }
  if (data.solutions && typeof data.solutions === 'object') {
    for (const [sid, dict] of Object.entries(data.solutions)) {
      if (dict && typeof dict === 'object') {
        try {
          localStorage.setItem(solKey(sid), JSON.stringify(dict));
        } catch (e) { /* ignore */ }
        solMemory.set(sid, dict);
      }
    }
  }
  listeners.forEach((fn) => fn());
  favListeners.forEach((fn) => fn());
  solListeners.forEach((fn) => fn());

  const touched = new Set([
    ...Object.keys(data.solved || {}),
    ...Object.keys(data.favorites || {}),
    ...Object.keys(data.solutions || {}),
  ]);
  touched.forEach((sid) => scheduleSubjectSync(sid, () => getSubjectPayload(sid)));
}

// ---- Cloud Sync Integration ------------------------------------------------

function getSubjectPayload(subjectId) {
  return {
    solved: [...load(subjectId)],
    favorites: [...loadFavorites(subjectId)],
    solutions: { ...loadSolutions(subjectId) },
  };
}

registerCloudSyncHook({
  getLocalAll() {
    const backup = exportBackup();
    const sids = new Set([
      ...Object.keys(backup.solved || {}),
      ...Object.keys(backup.favorites || {}),
      ...Object.keys(backup.solutions || {}),
      ...memory.keys(),
      ...favMemory.keys(),
      ...solMemory.keys(),
    ]);
    const out = {};
    for (const sid of sids) {
      out[sid] = getSubjectPayload(sid);
    }
    return out;
  },
  applyMergedSubject(sid, payload) {
    const solvedList = Array.isArray(payload.solved) ? payload.solved : [];
    const favList = Array.isArray(payload.favorites) ? payload.favorites : [];
    const solDict = payload.solutions && typeof payload.solutions === 'object' ? payload.solutions : {};

    memory.set(sid, new Set(solvedList));
    favMemory.set(sid, new Set(favList));
    solMemory.set(sid, { ...solDict });

    try { localStorage.setItem(key(sid), JSON.stringify(solvedList)); } catch (e) {}
    try { localStorage.setItem(favKey(sid), JSON.stringify(favList)); } catch (e) {}
    try { localStorage.setItem(solKey(sid), JSON.stringify(solDict)); } catch (e) {}

    listeners.forEach((fn) => fn(sid));
    favListeners.forEach((fn) => fn(sid));
    solListeners.forEach((fn) => fn(sid));
  },
});



