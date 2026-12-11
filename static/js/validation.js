
document.addEventListener("DOMContentLoaded", function () {

    const forms = document.querySelectorAll("form");

    forms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            if (!form.checkValidity()) {

                event.preventDefault();
                event.stopPropagation();

                form.reportValidity();

            }

        });

    });

    // Confirmation before deleting a job
    const deleteForms = document.querySelectorAll(
        ".delete-confirm"
    );

    deleteForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const result = confirm(
                "Are you sure you want to delete this job?"
            );

            if (!result) {
                event.preventDefault();
            }

        });

    });

});
