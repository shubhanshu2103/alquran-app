// Unfold Custom JavaScript for Al-Quran App

document.addEventListener('DOMContentLoaded', function() {
    // Initialize Islamic-themed admin enhancements
    initIslamicTheme();
    initAdminEnhancements();
    initQuranSearch();
    initIslamicAnimations();
});

function initIslamicTheme() {
    // Add Islamic greeting to admin header
    const adminHeader = document.querySelector('.admin-header');
    if (adminHeader) {
        const greeting = document.createElement('div');
        greeting.className = 'islamic-greeting';
        greeting.innerHTML = '<span style="color: #D4AF37; font-size: 0.9em;">السلام عليكم ورحمة الله وبركاته</span>';
        greeting.style.position = 'absolute';
        greeting.style.top = '10px';
        greeting.style.right = '20px';
        adminHeader.style.position = 'relative';
        adminHeader.appendChild(greeting);
    }

    // Add Islamic time display
    // updateIslamicTime();
    // setInterval(updateIslamicTime, 60000); // Update every minute
}

function updateIslamicTime() {
    const timeDisplay = document.querySelector('.islamic-time');
    if (!timeDisplay) {
        const timeContainer = document.createElement('div');
        timeContainer.className = 'islamic-time';
        timeContainer.style.cssText = `
            position: fixed;
            bottom: 20px;
            right: 20px;
            background: rgba(45, 90, 39, 0.9);
            color: white;
            padding: 8px 12px;
            border-radius: 6px;
            font-size: 0.8em;
            z-index: 1000;
            box-shadow: 0 2px 10px rgba(0,0,0,0.2);
        `;
        document.body.appendChild(timeContainer);
    }

    const now = new Date();
    const islamicTime = now.toLocaleDateString('ar-SA-u-ca-islamic', {
        day: 'numeric',
        month: 'long',
        year: 'numeric'
    });

    const timeContainer = document.querySelector('.islamic-time');
    if (timeContainer) {
        timeContainer.innerHTML = `
            <div>${now.toLocaleTimeString()}</div>
            <div style="font-size: 0.9em; opacity: 0.9;">${islamicTime}</div>
        `;
    }
}

function initAdminEnhancements() {
    // Enhanced search functionality
    const searchInputs = document.querySelectorAll('input[type="search"], .search-box');
    searchInputs.forEach(input => {
        input.addEventListener('focus', function() {
            this.style.borderColor = '#2D5A27';
            this.style.boxShadow = '0 0 0 3px rgba(45, 90, 39, 0.1)';
        });

        input.addEventListener('blur', function() {
            this.style.borderColor = '';
            this.style.boxShadow = '';
        });
    });

    // Add confirmation for important actions
    const deleteButtons = document.querySelectorAll('a[href*="delete"], input[value*="delete"]');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm('هل أنت متأكد من حذف هذا العنصر؟\nAre you sure you want to delete this item?')) {
                e.preventDefault();
            }
        });
    });

    // Enhance form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let hasErrors = false;

            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    field.style.borderColor = '#dc3545';
                    hasErrors = true;
                } else {
                    field.style.borderColor = '#2D5A27';
                }
            });

            if (hasErrors) {
                e.preventDefault();
                alert('يرجى ملء جميع الحقول المطلوبة\nPlease fill in all required fields');
            }
        });
    });
}

function initQuranSearch() {
    // Enhanced search for Quran-related content
    const searchBox = document.querySelector('.search-box, #searchbar');
    if (searchBox) {
        // Add search suggestions
        const suggestions = [
            'Al-Fatiha', 'Al-Baqarah', 'Al-Imran', 'An-Nisa',
            'Al-Maidah', 'Al-Anam', 'Al-Araf', 'Al-Anfal',
            'At-Tawbah', 'Yunus', 'Hud', 'Yusuf'
        ];

        const suggestionBox = document.createElement('div');
        suggestionBox.className = 'search-suggestions';
        suggestionBox.style.cssText = `
            position: absolute;
            top: 100%;
            left: 0;
            right: 0;
            background: white;
            border: 1px solid #ddd;
            border-top: none;
            max-height: 200px;
            overflow-y: auto;
            z-index: 1000;
            display: none;
        `;

        searchBox.parentElement.style.position = 'relative';
        searchBox.parentElement.appendChild(suggestionBox);

        searchBox.addEventListener('input', function() {
            const value = this.value.toLowerCase();
            if (value.length < 2) {
                suggestionBox.style.display = 'none';
                return;
            }

            const filtered = suggestions.filter(s =>
                s.toLowerCase().includes(value)
            );

            if (filtered.length > 0) {
                suggestionBox.innerHTML = filtered.map(s =>
                    `<div class="suggestion-item" style="padding: 8px 12px; cursor: pointer; border-bottom: 1px solid #eee;">${s}</div>`
                ).join('');
                suggestionBox.style.display = 'block';

                // Add click handlers
                suggestionBox.querySelectorAll('.suggestion-item').forEach(item => {
                    item.addEventListener('click', function() {
                        searchBox.value = this.textContent;
                        suggestionBox.style.display = 'none';
                    });
                });
            } else {
                suggestionBox.style.display = 'none';
            }
        });

        // Hide suggestions when clicking outside
        document.addEventListener('click', function(e) {
            if (!searchBox.contains(e.target) && !suggestionBox.contains(e.target)) {
                suggestionBox.style.display = 'none';
            }
        });
    }
}

function initIslamicAnimations() {
    // Add smooth Islamic-themed animations
    const cards = document.querySelectorAll('.card, .dashboard-widget');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
        card.classList.add('fade-in-card');
    });

    // Add CSS for animations
    const style = document.createElement('style');
    style.textContent = `
        @keyframes fadeInCard {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .fade-in-card {
            animation: fadeInCard 0.6s ease-out forwards;
        }

        .islamic-hover {
            transition: all 0.3s ease;
        }

        .islamic-hover:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 15px rgba(45, 90, 39, 0.2);
        }
    `;
    document.head.appendChild(style);

    // Add hover effects to buttons and links
    const interactiveElements = document.querySelectorAll('button, .btn, a[href]');
    interactiveElements.forEach(element => {
        if (!element.classList.contains('islamic-hover')) {
            element.classList.add('islamic-hover');
        }
    });
}

// Utility functions for Islamic calendar and prayers
function getIslamicDate() {
    const today = new Date();
    const islamicDate = today.toLocaleDateString('ar-SA-u-ca-islamic', {
        day: 'numeric',
        month: 'long',
        year: 'numeric',
        weekday: 'long'
    });
    return islamicDate;
}

function addPrayerTimeNotification() {
    // This would integrate with a prayer times API
    // For now, we'll add a placeholder
    const prayerNotice = document.createElement('div');
    prayerNotice.className = 'prayer-notice';
    prayerNotice.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: linear-gradient(45deg, #2D5A27, #1B365D);
        color: white;
        padding: 10px 15px;
        border-radius: 8px;
        font-size: 0.9em;
        z-index: 1001;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        display: none;
    `;

    prayerNotice.innerHTML = `
        <div>☪ وقت الصلاة يقترب</div>
        <div style="font-size: 0.8em; margin-top: 4px;">Prayer time approaching</div>
    `;

    document.body.appendChild(prayerNotice);

    // Show prayer notice at appropriate times (this would be dynamic)
    const now = new Date();
    const hour = now.getHours();

    // Example: Show before major prayer times
    if ([4, 11, 14, 17, 19].includes(hour)) {
        prayerNotice.style.display = 'block';
        setTimeout(() => {
            prayerNotice.style.display = 'none';
        }, 10000); // Hide after 10 seconds
    }
}

// Initialize prayer notifications
// setTimeout(addPrayerTimeNotification, 2000);

// Export functions for external use
window.AlQuranAdmin = {
    updateIslamicTime,
    getIslamicDate,
    addPrayerTimeNotification
};
