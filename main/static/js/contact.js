document.addEventListener("DOMContentLoaded", function () {
    const form = document.getElementById("contactForm");
    const phone = document.getElementById("phone");

    // Auto-format phone as 123-456-7890
    phone.addEventListener("input", function (e) {
        let digits = phone.value.replace(/\D/g, ""); // Remove non-digits
        if (digits.length > 10) digits = digits.slice(0, 10);

        let formatted = digits;
        if (digits.length > 6) {
            formatted = `${digits.slice(0,3)}-${digits.slice(3,6)}-${digits.slice(6)}`;
        } else if (digits.length > 3) {
            formatted = `${digits.slice(0,3)}-${digits.slice(3)}`;
        }

        phone.value = formatted;
    });

    form.addEventListener("submit", function (event) {
        let isValid = true;

        // Name validation
        const name = document.getElementById("name");
        const namePattern = /^[A-Za-z\s]{3,}$/;
        if (!namePattern.test(name.value.trim())) {
            isValid = false;
            name.classList.add("is-invalid");
        } else {
            name.classList.remove("is-invalid");
        }

        // Email validation
        const email = document.getElementById("email");
        const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailPattern.test(email.value.trim())) {
            isValid = false;
            email.classList.add("is-invalid");
        } else {
            email.classList.remove("is-invalid");
        }

        // Phone validation: exactly 10 digits (ignore formatting)
        const phoneDigits = phone.value.replace(/\D/g, "");
        if (!/^\d{10}$/.test(phoneDigits)) {
            isValid = false;
            phone.classList.add("is-invalid");
        } else {
            phone.classList.remove("is-invalid");
        }

        // Subject validation
        const subject = document.getElementById("subject");
        if (subject.value.trim().length < 5) {
            isValid = false;
            subject.classList.add("is-invalid");
        } else {
            subject.classList.remove("is-invalid");
        }

        // Message validation
        const message = document.getElementById("message");
        if (message.value.trim().length < 10) {
            isValid = false;
            message.classList.add("is-invalid");
        } else {
            message.classList.remove("is-invalid");
        }

        if (!isValid) {
            event.preventDefault();
            event.stopPropagation();
        }
    });
});
