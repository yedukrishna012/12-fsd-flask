document.addEventListener("DOMContentLoaded", () => {

    const toggleButtons = document.querySelectorAll(".password-toggle");

    toggleButtons.forEach((button) => {

        button.addEventListener("click", () => {

            const targetId = button.dataset.target;
            const passwordInput = document.getElementById(targetId);

            if (!passwordInput) {
                return;
            }

            if (passwordInput.type === "password") {

                passwordInput.type = "text";
                button.textContent = "Hide";
                button.setAttribute("aria-label", "Hide password");

            } else {

                passwordInput.type = "password";
                button.textContent = "Show";
                button.setAttribute("aria-label", "Show password");

            }

        });

    });

});
