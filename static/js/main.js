// Mobile menu toggle
document.addEventListener('DOMContentLoaded', function() {
    const mobileMenuBtn = document.querySelector('.mobile-menu-btn');
    if (mobileMenuBtn) {
        mobileMenuBtn.addEventListener('click', function() {
            document.getElementById('main-nav').classList.toggle('active');
        });
    }
});

// Dictionary search functionality
function setupDictionarySearch() {
    const searchBtn = document.getElementById('search-btn');
    const searchInput = document.getElementById('word-search');
    
    if (!searchBtn || !searchInput) return;
    
    async function performSearch() {
        const word = searchInput.value.trim();
        if (!word) {
            alert('Please enter a word to search.');
            return;
        }
        
        try {
            const response = await fetch('/api/dictionary/search', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ word: word })
            });
            
            const data = await response.json();
            displayDictionaryResult(data);
        } catch (error) {
            console.error('Error:', error);
            alert('An error occurred while searching.');
        }
    }
    
    searchBtn.addEventListener('click', performSearch);
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') performSearch();
    });
}

// Translation functionality
function setupTranslation() {
    const translateBtn = document.getElementById('translate-btn');
    if (!translateBtn) return;
    
    translateBtn.addEventListener('click', async function() {
        const sourceText = document.getElementById('source-text').value;
        const sourceLang = document.getElementById('source-language').value;
        const targetLang = document.getElementById('target-language').value;
        
        try {
            const response = await fetch('/api/translate', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    text: sourceText,
                    source_lang: sourceLang,
                    target_lang: targetLang
                })
            });
            
            const data = await response.json();
            document.getElementById('translated-text').value = data.translated_text;
        } catch (error) {
            console.error('Error:', error);
        }
    });
}

// Initialize all functions
document.addEventListener('DOMContentLoaded', function() {
    setupDictionarySearch();
    setupTranslation();
    
    // Animate progress bars
    const progressBars = document.querySelectorAll('.progress-fill');
    progressBars.forEach(bar => {
        const width = bar.style.width;
        bar.style.width = '0%';
        setTimeout(() => {
            bar.style.width = width;
        }, 300);
    });
});