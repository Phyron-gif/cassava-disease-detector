const HISTORY_KEY = "cassava-care-prediction-history";
const MAX_HISTORY_ENTRIES = 30;

function readStoredHistory() {
  try {
    const saved = window.localStorage.getItem(HISTORY_KEY);
    if (!saved) return [];
    const parsed = JSON.parse(saved);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function saveHistory(entries) {
  try {
    window.localStorage.setItem(HISTORY_KEY, JSON.stringify(entries));
  } catch (error) {
    console.warn("Prediction history could not be saved in this browser.", error);
  }
  return entries;
}

export function getHistory() {
  return readStoredHistory();
}

export function addHistoryEntry(entry) {
  const newEntry = {
    ...entry,
    id: `${Date.now()}-${Math.random().toString(36).slice(2, 9)}`,
    timestamp: Date.now(),
  };

  const updated = [newEntry, ...readStoredHistory()].slice(0, MAX_HISTORY_ENTRIES);
  return saveHistory(updated);
}

export function deleteHistoryEntry(id) {
  const updated = readStoredHistory().filter((entry) => entry.id !== id);
  return saveHistory(updated);
}

export function clearHistory() {
  saveHistory([]);
  return [];
}
