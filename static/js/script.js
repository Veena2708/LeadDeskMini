/* ==========================================================================
   LeadDesk Mini - Client-Side JavaScript Engine & Form Validation
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
    console.log('⚡ LeadDesk Mini SaaS Engine Initialized.');

    // 1. Auto-dismiss Flash Alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transform = 'translateX(50px)';
            alert.style.transition = 'all 0.4s ease';
            setTimeout(() => alert.remove(), 400);
        }, 5000);
    });

    // 2. Client-Side Lead Form Validation
    const leadForm = document.getElementById('publicLeadForm');
    if (leadForm) {
        const nameInput = document.getElementById('name');
        const emailInput = document.getElementById('email');
        const budgetSelect = document.getElementById('budget');
        const messageInput = document.getElementById('message');

        const nameError = document.getElementById('nameError');
        const emailError = document.getElementById('emailError');
        const budgetError = document.getElementById('budgetError');
        const messageError = document.getElementById('messageError');

        // Regex for standard Email Validation
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

        // Helper: Set Field Error
        function setError(input, errorElement, message) {
            input.style.borderColor = 'var(--danger)';
            input.style.boxShadow = '0 0 0 3px rgba(239, 68, 68, 0.2)';
            if (errorElement) {
                errorElement.innerText = message;
                errorElement.style.display = 'block';
            }
        }

        // Helper: Clear Field Error
        function clearError(input, errorElement) {
            input.style.borderColor = 'var(--border-color)';
            input.style.boxShadow = 'none';
            if (errorElement) {
                errorElement.innerText = '';
                errorElement.style.display = 'none';
            }
        }

        // Real-Time Input Event Listeners
        if (nameInput) {
            nameInput.addEventListener('input', () => {
                if (nameInput.value.trim().length >= 2) clearError(nameInput, nameError);
            });
        }

        if (emailInput) {
            emailInput.addEventListener('input', () => {
                if (emailRegex.test(emailInput.value.trim())) clearError(emailInput, emailError);
            });
        }

        if (budgetSelect) {
            budgetSelect.addEventListener('change', () => {
                if (budgetSelect.value !== "") clearError(budgetSelect, budgetError);
            });
        }

        if (messageInput) {
            messageInput.addEventListener('input', () => {
                if (messageInput.value.trim().length >= 10) clearError(messageInput, messageError);
            });
        }

        // On Submit Validation Interceptor
        leadForm.addEventListener('submit', (e) => {
            let isValid = true;

            // Validate Name
            if (!nameInput || nameInput.value.trim().length < 2) {
                setError(nameInput, nameError, 'Please enter a valid full name (at least 2 characters).');
                isValid = false;
            } else {
                clearError(nameInput, nameError);
            }

            // Validate Email
            if (!emailInput || !emailRegex.test(emailInput.value.trim())) {
                setError(emailInput, emailError, 'Please enter a valid work email address.');
                isValid = false;
            } else {
                clearError(emailError);
            }

            // Validate Budget Selection
            if (!budgetSelect || budgetSelect.value === "") {
                setError(budgetSelect, budgetError, 'Please select your estimated project budget.');
                isValid = false;
            } else {
                clearError(budgetSelect, budgetError);
            }

            // Validate Message Length
            if (!messageInput || messageInput.value.trim().length < 10) {
                setError(messageInput, messageError, 'Please describe your project requirements (min 10 characters).');
                isValid = false;
            } else {
                clearError(messageInput, messageError);
            }

            // Prevent form dispatch if client validation fails
            if (!isValid) {
                e.preventDefault();
                console.warn('⚠️ Client-side validation failed. Form submission halted.');
            }
        });
    }
});