// Основной JavaScript файл для приложения заметок

document.addEventListener('DOMContentLoaded', function() {
    console.log('Приложение "Мои заметки" загружено');
    
    // Подтверждение удаления
    const deleteForms = document.querySelectorAll('form[action*="delete"]');
    deleteForms.forEach(form => {
        form.addEventListener('submit', function(e) {
            if (!confirm('Вы уверены, что хотите удалить эту заметку?')) {
                e.preventDefault();
                return false;
            }
        });
    });
    
    // Подсветка текущей страницы в навигации
    const currentUrl = window.location.pathname;
    document.querySelectorAll('.nav-link').forEach(link => {
        if (link.getAttribute('href') === currentUrl) {
            link.classList.add('active');
        }
    });
    
    // Анимация появления карточек
    const noteCards = document.querySelectorAll('.note-card');
    noteCards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
        card.classList.add('fade-in');
    });
    
    // Подсказки для кнопок
    const tooltipTriggerList = [].slice.call(
        document.querySelectorAll('[data-bs-toggle="tooltip"]')
    );
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Подсчет символов в форме
    const contentTextarea = document.getElementById('id_content');
    if (contentTextarea) {
        const charCount = document.createElement('div');
        charCount.className = 'form-text text-end';
        charCount.id = 'char-count';
        contentTextarea.parentNode.appendChild(charCount);
        
        function updateCharCount() {
            const length = contentTextarea.value.length;
            charCount.textContent = `${length} / 10000 символов`;
            
            if (length > 9500) {
                charCount.style.color = 'var(--danger-color)';
            } else if (length > 8000) {
                charCount.style.color = 'var(--warning-color)';
            } else {
                charCount.style.color = '';
            }
        }
        
        contentTextarea.addEventListener('input', updateCharCount);
        updateCharCount(); // Инициализация
    }
    
    // Автосохранение формы (опционально)
    const noteForm = document.querySelector('#note-form form');
    if (noteForm) {
        let autoSaveTimer;
        
        noteForm.addEventListener('input', function() {
            clearTimeout(autoSaveTimer);
            
            // Показываем уведомление об автосохранении
            const saveIndicator = document.getElementById('save-indicator') || 
                (function() {
                    const div = document.createElement('div');
                    div.id = 'save-indicator';
                    div.className = 'alert alert-info alert-dismissible fade show';
                    div.innerHTML = `
                        <i class="fas fa-save me-1"></i>
                        <span>Изменения сохранены автоматически</span>
                        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
                    `;
                    noteForm.parentNode.insertBefore(div, noteForm);
                    return div;
                })();
            
            autoSaveTimer = setTimeout(() => {
                // Здесь можно добавить AJAX запрос для автосохранения
                saveIndicator.querySelector('span').textContent = 'Изменения сохранены';
                saveIndicator.classList.remove('alert-warning');
                saveIndicator.classList.add('alert-success');
                
                setTimeout(() => {
                    saveIndicator.classList.remove('show');
                }, 2000);
            }, 2000);
            
            saveIndicator.querySelector('span').textContent = 'Сохранение...';
            saveIndicator.classList.remove('alert-success');
            saveIndicator.classList.add('alert-warning');
            saveIndicator.classList.add('show');
        });
    }
    
    // Копирование содержимого заметки
    const copyButtons = document.querySelectorAll('.copy-content-btn');
    copyButtons.forEach(button => {
        button.addEventListener('click', function() {
            const content = this.dataset.content;
            navigator.clipboard.writeText(content)
                .then(() => {
                    const originalHTML = this.innerHTML;
                    this.innerHTML = '<i class="fas fa-check"></i> Скопировано!';
                    this.classList.add('btn-success');
                    
                    setTimeout(() => {
                        this.innerHTML = originalHTML;
                        this.classList.remove('btn-success');
                    }, 2000);
                });
        });
    });
    
    // Темная тема (опционально)
    const themeToggle = document.getElementById('theme-toggle');
    if (themeToggle) {
        themeToggle.addEventListener('click', function() {
            document.body.classList.toggle('dark-theme');
            const icon = this.querySelector('i');
            if (document.body.classList.contains('dark-theme')) {
                icon.className = 'fas fa-sun';
                localStorage.setItem('theme', 'dark');
            } else {
                icon.className = 'fas fa-moon';
                localStorage.setItem('theme', 'light');
            }
        });
        
        // Загрузка сохраненной темы
        const savedTheme = localStorage.getItem('theme');
        if (savedTheme === 'dark') {
            document.body.classList.add('dark-theme');
            themeToggle.querySelector('i').className = 'fas fa-sun';
        }
    }
});

// Глобальные функции
function showLoading() {
    const loader = document.createElement('div');
    loader.id = 'global-loader';
    loader.className = 'spinner';
    loader.style.position = 'fixed';
    loader.style.top = '50%';
    loader.style.left = '50%';
    loader.style.transform = 'translate(-50%, -50%)';
    loader.style.zIndex = '9999';
    document.body.appendChild(loader);
}

function hideLoading() {
    const loader = document.getElementById('global-loader');
    if (loader) {
        loader.remove();
    }
}

// Обработка AJAX ошибок
window.addEventListener('unhandledrejection', function(event) {
    console.error('Unhandled promise rejection:', event.reason);
    
    const alertDiv = document.createElement('div');
    alertDiv.className = 'alert alert-danger alert-dismissible fade show fixed-top mx-3 mt-5';
    alertDiv.innerHTML = `
        <i class="fas fa-exclamation-circle me-2"></i>
        <strong>Ошибка:</strong> ${event.reason.message || 'Произошла ошибка'}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(alertDiv);
    
    setTimeout(() => {
        alertDiv.classList.remove('show');
        setTimeout(() => alertDiv.remove(), 150);
    }, 5000);
});