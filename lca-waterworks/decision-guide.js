/* Presentation only: remember the introductory disclosure; no model/report access. */
(() => {
  const details = document.getElementById('ww-workflow');
  if (!details) return;
  const key = 'waterworks-workflow-open-v1';
  try {
    const saved = localStorage.getItem(key);
    if (saved !== null) details.open = saved === 'true';
  } catch { /* The guide remains usable when browser storage is unavailable. */ }
  const save = open => {
    try { localStorage.setItem(key, String(open)); } catch { /* Optional preference. */ }
  };
  // Persist synchronously so an immediate navigation cannot outrun toggle.
  details.querySelector('summary').addEventListener('click', () => save(!details.open));
  details.addEventListener('toggle', () => save(details.open));
})();
