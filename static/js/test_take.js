document.addEventListener("DOMContentLoaded", () => {
    const cards = document.querySelectorAll('.question-card');
    const total = cards.length;
    let current = 0;
  
    const prevBtn = document.getElementById('prev-btn');
    const nextBtn = document.getElementById('next-btn');
    const progressBar = document.getElementById('progress-bar');
  
    // Обновить отображение вопроса и прогресс
    function showQuestion(idx) {
      cards.forEach((c, i) => c.style.display = i === idx ? '' : 'none');
      prevBtn.disabled = idx === 0;
      nextBtn.textContent = idx === total - 1 ? 'Завершить' : 'Следующий →';
      const pct = Math.round(((idx + 1) / total) * 100);
      progressBar.style.width = pct + '%';
      progressBar.textContent = `${idx + 1} / ${total}`;
    }
  
    prevBtn.addEventListener('click', () => {
      if (current > 0) {
        current--;
        showQuestion(current);
      }
    });
  
    nextBtn.addEventListener('click', () => {
      if (current < total - 1) {
        current++;
        showQuestion(current);
      } else {
        document.getElementById('test-form').submit();
      }
    });
  
    showQuestion(current);
  
    // Таймер
    const timerEl = document.getElementById('timer');
    if (timerEl) {
      let seconds = parseInt("{{ duration }}");
      function tick() {
        if (seconds <= 0) {
          document.getElementById('test-form').submit();
          return;
        }
        seconds--;
        const m = Math.floor(seconds / 60).toString().padStart(2, '0');
        const s = (seconds % 60).toString().padStart(2, '0');
        timerEl.textContent = `${m}:${s}`;
        setTimeout(tick, 1000);
      }
      tick();
    }
  });
  