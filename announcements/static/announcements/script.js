document.addEventListener('DOMContentLoaded', function () {
  const btn = document.getElementById('toggle-btn');
  const full = document.getElementById('full');
  const preview = document.getElementById('preview');

  if (!btn) return;

  btn.addEventListener('click', function () {
    const state = btn.getAttribute('data-state');
    if (state === 'more') {
      // show full, hide preview
      if (full) full.style.display = 'block';
      if (preview) preview.style.display = 'none';
      btn.textContent = 'Read less';
      btn.setAttribute('data-state', 'less');
    } else {
      if (full) full.style.display = 'none';
      if (preview) preview.style.display = 'block';
      btn.textContent = 'Read more';
      btn.setAttribute('data-state', 'more');
    }
  });
});
