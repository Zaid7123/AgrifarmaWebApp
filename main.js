// AgriFarma - Main JavaScript

/**
 * Fix layout shift from scrollbar (compatibility for older browsers)
 */
function fixScrollbarShift() {
    // Reserve scrollbar width on page load
    const scrollbarWidth = window.innerWidth - document.documentElement.clientWidth;
    
    if (scrollbarWidth > 0) {
        document.documentElement.style.paddingRight = scrollbarWidth + 'px';
    }
    
    // Re-check on window resize
    window.addEventListener('resize', () => {
        const newScrollbarWidth = window.innerWidth - document.documentElement.clientWidth;
        if (newScrollbarWidth > 0) {
            document.documentElement.style.paddingRight = newScrollbarWidth + 'px';
        } else {
            document.documentElement.style.paddingRight = '0';
        }
    });
}

// Apply scrollbar fix before DOM loads
fixScrollbarShift();

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    initializeTooltips();
    
    // Initialize popovers
    initializePopovers();
    
    // Add smooth scrolling
    addSmoothScrolling();
    
    // Auto-dismiss alerts
    autoDismissAlerts();
    
    // Initialize dropdowns
    initializeDropdowns();
    
    // Initialize button groups
    initializeButtonGroups();
    
    // Handle responsive navbar
    handleResponsiveNavbar();
    
    // Initialize dark mode
    initializeDarkMode();
    
    // Prevent layout shift on modal open
    preventModalLayoutShift();
    
    // Add global touch handling for dropdown closure
    addGlobalTouchHandling();
});

/**
 * Global touch handling to close dropdowns when clicking outside
 */
function addGlobalTouchHandling() {
    document.addEventListener('touchend', function(e) {
        // Check if click is outside any dropdown
        const openDropdowns = document.querySelectorAll('.dropdown-menu.show');
        
        openDropdowns.forEach(menu => {
            const toggle = menu.previousElementSibling;
            
            // Check if touch target is outside the dropdown and its toggle
            if (toggle && !toggle.contains(e.target) && !menu.contains(e.target)) {
                menu.classList.remove('show');
                if (toggle.classList.contains('dropdown-toggle')) {
                    toggle.setAttribute('aria-expanded', 'false');
                }
            }
        });
    }, true);
}

/**
 * Initialize Bootstrap Dropdowns with touch support
 */
function initializeDropdowns() {
    const dropdownElements = document.querySelectorAll('.dropdown-toggle');
    
    dropdownElements.forEach(el => {
        // Initialize Bootstrap dropdown
        const dropdown = new bootstrap.Dropdown(el);
        
        // Add touch-friendly event handling
        el.addEventListener('touchstart', function(e) {
            // Prevent default to avoid double-tap zoom
            e.preventDefault();
            e.stopPropagation();
            
            // Check if dropdown is already showing
            const menu = this.nextElementSibling;
            if (menu && menu.classList.contains('show')) {
                dropdown.hide();
            } else {
                dropdown.show();
            }
        });
        
        // Also handle regular click
        el.addEventListener('click', function(e) {
            e.preventDefault();
            e.stopPropagation();
        });
        
        // Get the dropdown menu
        const menu = el.nextElementSibling;
        if (menu && menu.classList.contains('dropdown-menu')) {
            // Close dropdown when a menu item is clicked
            menu.querySelectorAll('.dropdown-item').forEach(item => {
                item.addEventListener('click', function() {
                    dropdown.hide();
                });
                
                // Touch support for dropdown items
                item.addEventListener('touchend', function(e) {
                    e.stopPropagation();
                });
            });
        }
    });
}

/**
 * Initialize button groups with proper click handling
 */
function initializeButtonGroups() {
    const btnGroups = document.querySelectorAll('.btn-group');
    btnGroups.forEach(group => {
        const buttons = group.querySelectorAll('.btn');
        buttons.forEach(btn => {
            btn.addEventListener('click', function(e) {
                // Remove active class from all buttons in this group
                buttons.forEach(b => b.classList.remove('btn-success', 'active'));
                buttons.forEach(b => {
                    if (b !== this && b.classList.contains('btn-outline-success')) {
                        b.classList.add('btn-outline-success');
                    }
                });
                // Add active class to clicked button
                this.classList.add('btn-success', 'active');
            });
        });
    });
}

/**
 * Handle responsive navbar collapse with improved touch support
 */
function handleResponsiveNavbar() {
    const navbarToggler = document.querySelector('.navbar-toggler');
    const navbarCollapse = document.querySelector('.navbar-collapse');
    
    if (!navbarCollapse) return;
    
    // Close navbar when a non-dropdown link is clicked
    navbarCollapse.querySelectorAll('a:not([role="button"])').forEach(link => {
        link.addEventListener('click', function(e) {
            // Check if this is NOT a dropdown toggle
            if (!this.classList.contains('dropdown-toggle') && navbarToggler) {
                const isExpanded = navbarToggler.getAttribute('aria-expanded') === 'true';
                if (isExpanded) {
                    navbarToggler.click();
                }
            }
        });
    });
    
    // Touch event handler for navbar toggler
    if (navbarToggler) {
        navbarToggler.addEventListener('touchend', function(e) {
            e.preventDefault();
            e.stopPropagation();
            this.click();
        });
    }
    
    // Close any open dropdowns when navbar collapses on mobile
    if (navbarToggler) {
        navbarToggler.addEventListener('click', function() {
            setTimeout(() => {
                const isCollapsed = this.getAttribute('aria-expanded') === 'false';
                if (isCollapsed) {
                    // Close all open dropdowns
                    document.querySelectorAll('.dropdown-menu.show').forEach(menu => {
                        menu.classList.remove('show');
                    });
                }
            }, 50);
        });
    }
}

/**
 * Prevent layout shift when modals open
 */
function preventModalLayoutShift() {
    const modals = document.querySelectorAll('.modal');
    
    modals.forEach(modal => {
        modal.addEventListener('show.bs.modal', function() {
            // Don't let Bootstrap add padding-right to body
            // Our CSS already handles scrollbar space
        });
        
        modal.addEventListener('hidden.bs.modal', function() {
            // Ensure layout is stable after modal closes
            document.body.style.paddingRight = '0';
        });
    });
}
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/**
 * Initialize Bootstrap Popovers
 */
function initializePopovers() {
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function(popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
}

/**
 * Add smooth scrolling to all links
 */
function addSmoothScrolling() {
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

/**
 * Auto-dismiss alerts after 5 seconds
 */
function autoDismissAlerts() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
}

/**
 * Format currency
 */
function formatCurrency(value) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(value);
}

/**
 * Show loading spinner
 */
function showSpinner(element) {
    element.innerHTML = '<div class="text-center"><div class="spinner"></div></div>';
}

/**
 * Validate email format
 */
function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

/**
 * Validate password strength
 */
function getPasswordStrength(password) {
    let strength = 0;
    
    if (password.length >= 8) strength++;
    if (password.match(/[a-z]+/)) strength++;
    if (password.match(/[A-Z]+/)) strength++;
    if (password.match(/[0-9]+/)) strength++;
    if (password.match(/[\W_]+/)) strength++;
    
    return strength;
}

/**
 * Truncate text
 */
function truncateText(text, length) {
    if (text.length > length) {
        return text.substring(0, length) + '...';
    }
    return text;
}

/**
 * Debounce function
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * Throttle function
 */
function throttle(func, limit) {
    let inThrottle;
    return function(...args) {
        if (!inThrottle) {
            func.apply(this, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

/**
 * Get query parameter from URL
 */
function getQueryParam(param) {
    const urlParams = new URLSearchParams(window.location.search);
    return urlParams.get(param);
}

/**
 * Add query parameter to URL
 */
function addQueryParam(param, value) {
    const url = new URL(window.location);
    url.searchParams.set(param, value);
    window.history.pushState({}, '', url);
}

/**
 * Check if element is in viewport
 */
function isInViewport(element) {
    const rect = element.getBoundingClientRect();
    return (
        rect.top >= 0 &&
        rect.left >= 0 &&
        rect.bottom <= (window.innerHeight || document.documentElement.clientHeight) &&
        rect.right <= (window.innerWidth || document.documentElement.clientWidth)
    );
}

/**
 * Animate count up
 */
function animateCount(element, target, duration = 2000) {
    let current = 0;
    const increment = target / (duration / 16);
    
    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            element.textContent = target;
            clearInterval(timer);
        } else {
            element.textContent = Math.floor(current);
        }
    }, 16);
}

/**
 * Handle form submission with AJAX
 */
function submitFormAjax(form) {
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const formData = new FormData(form);
        const url = form.getAttribute('action');
        
        try {
            const response = await fetch(url, {
                method: 'POST',
                body: formData
            });
            
            if (response.ok) {
                const data = await response.json();
                // Handle success
                console.log('Form submitted successfully', data);
            } else {
                // Handle error
                console.error('Form submission failed');
            }
        } catch (error) {
            console.error('Error submitting form:', error);
        }
    });
}

/**
 * Add dark mode toggle
 */
function initializeDarkMode() {
    const darkModeToggle = document.getElementById('darkModeToggle');
    
    if (darkModeToggle) {
        darkModeToggle.addEventListener('click', () => {
            document.body.classList.toggle('dark-mode');
            localStorage.setItem('darkMode', document.body.classList.contains('dark-mode'));
        });
        
        // Check for saved dark mode preference
        if (localStorage.getItem('darkMode') === 'true') {
            document.body.classList.add('dark-mode');
        }
    }
}

/**
 * Log analytics event
 */
function logAnalytics(event, data = {}) {
    console.log(`[Analytics] ${event}`, data);
    // Send to analytics service
}

// Initialize dark mode on page load
initializeDarkMode();

// Utility: Show notification
function showNotification(message, type = 'info', duration = 3000) {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.setAttribute('role', 'alert');
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.insertBefore(alertDiv, document.body.firstChild);
    
    setTimeout(() => {
        const bsAlert = new bootstrap.Alert(alertDiv);
        bsAlert.close();
    }, duration);
}

/**
 * Auto-close navbar on small screens after scroll
 */
window.addEventListener('scroll', throttle(() => {
    const navbarToggler = document.querySelector('.navbar-toggler');
    const navbarCollapse = document.querySelector('.navbar-collapse');
    
    if (navbarCollapse && navbarToggler && !navbarToggler.classList.contains('collapsed')) {
        if (window.scrollY > 50) {
            navbarToggler.click();
        }
    }
}, 200));
