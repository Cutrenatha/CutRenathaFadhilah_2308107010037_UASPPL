// ===== GENRE FILTER (Home Page) =====
document.addEventListener('DOMContentLoaded', function () {
  const buttons = document.querySelectorAll('#filter-buttons .genre-pill');
  const cards = document.querySelectorAll('.studio-card-wrap');
  const emptyMsg = document.getElementById('empty-msg');

  if (!buttons.length) return;

  buttons.forEach(btn => {
    btn.addEventListener('click', () => {
      buttons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      const genre = btn.dataset.genre;
      let visible = 0;

      cards.forEach(card => {
        if (genre === 'all' || card.dataset.genre === genre) {
          card.classList.add('visible');
          visible++;
        } else {
          card.classList.remove('visible');
        }
      });

      if (emptyMsg) {
        emptyMsg.style.display = visible === 0 ? 'block' : 'none';
      }
    });
  });
});
