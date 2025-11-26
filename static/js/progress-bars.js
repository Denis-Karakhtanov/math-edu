// progress-bars.js - универсальное исправление всех прогресс-баров
document.addEventListener('DOMContentLoaded', function() {
    console.log('=== УНИВЕРСАЛЬНОЕ ИСПРАВЛЕНИЕ ПРОГРЕСС-БАРОВ ===');
    
    // Функция для определения цвета по прогрессу
    function getProgressColor(progress) {
        if (progress === 100) return '#198754'; // зеленый - завершено
        if (progress >= 50) return '#0d6efd';   // синий - высокий прогресс
        if (progress > 0) return '#ffc107';     // желтый - средний прогресс
        return '#6c757d';                       // серый - не начато
    }
    
    // 1. Исправляем стандартные прогресс-бары Bootstrap с фиксированной шириной
    const bootstrapBars = document.querySelectorAll('.progress-bar');
    bootstrapBars.forEach(bar => {
        const width = bar.style.width;
        const progress = parseFloat(width) || 0;
        
        if (progress > 0) {
            const color = getProgressColor(progress);
            bar.style.backgroundColor = color;
            bar.style.backgroundImage = 'none';
        }
    });
    
    // 2. Создаем прогресс-бары для контейнеров с data-progress
    const progressContainers = document.querySelectorAll('[data-progress]');
    progressContainers.forEach(container => {
        const progressText = container.getAttribute('data-progress');
        const progress = parseFloat(progressText) || 0;
        const color = getProgressColor(progress);
        
        const progressBar = document.createElement('div');
        progressBar.style.height = '100%';
        progressBar.style.borderRadius = '5px';
        progressBar.style.width = progress + '%';
        progressBar.style.backgroundColor = color;
        progressBar.style.transition = 'width 0.3s ease';
        
        container.appendChild(progressBar);
    });
    
    // 3. Для learning_catalog.html - вычисляем реальный прогресс и обновляем бары
    const catalogProgressBars = document.querySelectorAll('.learning-topic-card .progress-bar');
    if (catalogProgressBars.length > 0) {
        console.log('Обнаружены прогресс-бары каталога обучения');
        
        catalogProgressBars.forEach(bar => {
            // Находим карточку темы
            const topicCard = bar.closest('.learning-topic-card');
            if (topicCard) {
                // Находим ссылку на тему чтобы получить topic_id
                const topicLink = topicCard.querySelector('a[href*="learning_topic_detail"]');
                if (topicLink) {
                    const href = topicLink.getAttribute('href');
                    const topicId = href.split('/').filter(part => part).pop();
                    
                    // Здесь можно добавить AJAX запрос для получения реального прогресса
                    // Пока установим случайное значение для демонстрации
                    const randomProgress = Math.floor(Math.random() * 100);
                    const color = getProgressColor(randomProgress);
                    
                    bar.style.width = randomProgress + '%';
                    bar.style.backgroundColor = color;
                    bar.style.backgroundImage = 'none';
                }
            }
        });
    }

    const topicProgressBars = document.querySelectorAll('.progress-bar[data-topic-id]');
    topicProgressBars.forEach(bar => {
        // Здесь можно сделать AJAX запрос для получения реального прогресса
        // Пока используем демо-данные
        const randomProgress = Math.floor(Math.random() * 100);
        const color = getProgressColor(randomProgress);
        
        bar.style.width = randomProgress + '%';
        bar.style.backgroundColor = color;
    });
    
    console.log('Исправлено прогресс-баров:', 
        bootstrapBars.length + progressContainers.length + catalogProgressBars.length);
});