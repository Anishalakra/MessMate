document.addEventListener("DOMContentLoaded", function () {

    const form = document.querySelector("form");
    const submitBtn = document.querySelector("button[type='submit']");

    const password1 = document.getElementById("id_password1");
    const password2 = document.getElementById("id_password2");
    const year = document.getElementById("id_year");
    const fileInput = document.getElementById("id_admission_slip");

    // Password Match Validation
    if (password2) {
        password2.addEventListener("keyup", function () {

            if (password1.value !== password2.value) {
                password2.setCustomValidity("Passwords do not match");
            } else {
                password2.setCustomValidity("");
            }

        });
    }

    // Year Validation
    if (year) {

        year.addEventListener("input", function () {

            let value = parseInt(this.value);

            if (value < 1 || value > 5) {
                this.setCustomValidity("Year must be between 1 and 5");
            } else {
                this.setCustomValidity("");
            }

        });

    }

    // Show Selected File Name
    if (fileInput) {

        fileInput.addEventListener("change", function () {

            if (this.files.length > 0) {
                alert("Selected File: " + this.files[0].name);
            }

        });

    }

    // Disable Button After Submit
    form.addEventListener("submit", function () {

        submitBtn.disabled = true;
        submitBtn.innerHTML = "Registering...";

    });

});
