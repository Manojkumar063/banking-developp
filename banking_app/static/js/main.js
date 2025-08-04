// Form validation
document.addEventListener('DOMContentLoaded', function() {
    // Transfer form validation
    const transferForm = document.querySelector('.transfer-form form');
    if (transferForm) {
        transferForm.addEventListener('submit', function(e) {
            const fromAccount = document.getElementById('from_account');
            const toAccount = document.getElementById('to_account');
            const amount = document.getElementById('amount');

            if (fromAccount.value === toAccount.value) {
                e.preventDefault();
                alert('Cannot transfer to the same account');
            }

            if (parseFloat(amount.value) <= 0) {
                e.preventDefault();
                alert('Amount must be greater than 0');
            }
        });
    }

    // Password validation for registration
    const registerForm = document.querySelector('form[action*="register"]');
    if (registerForm) {
        registerForm.addEventListener('submit', function(e) {
            const password = document.getElementById('password');
            if (password.value.length < 6) {
                e.preventDefault();
                alert('Password must be at least 6 characters long');
            }
        });
    }
});

// Auto-logout after inactivity
let inactivityTimeout;
const TIMEOUT_DURATION = 15 * 60 * 1000; // 15 minutes

function resetInactivityTimer() {
    clearTimeout(inactivityTimeout);
    inactivityTimeout = setTimeout(() => {
        window.location.href = '/logout';
    }, TIMEOUT_DURATION);
}

document.addEventListener('mousemove', resetInactivityTimer);
document.addEventListener('keypress', resetInactivityTimer);

// Initialize tooltips and other UI enhancements
document.addEventListener('DOMContentLoaded', function() {
    // Add confirmation for important actions
    const confirmActions = document.querySelectorAll('[data-confirm]');
    confirmActions.forEach(element => {
        element.addEventListener('click', function(e) {
            if (!confirm(this.dataset.confirm)) {
                e.preventDefault();
            }
        });
    });
});
