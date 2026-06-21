document.addEventListener("DOMContentLoaded", () => {

    console.log("REGISTER JS RUNNING");

    const modal = document.getElementById("registerModal");

    const btn = document.getElementById("registerBtn");

    const closeBtn = document.getElementById("closeBtn");

    const cancelBtn = document.getElementById("cancelBtn");

    const form = document.getElementById("registerForm");

    const message = document.getElementById("registerMessage");

    // OPEN MODAL
    btn.onclick = () => {

        modal.style.display = "flex";
    };

    // CLOSE X
    closeBtn.onclick = () => {

        modal.style.display = "none";
    };

    // CANCEL BUTTON


    // SUBMIT FORM
    form.addEventListener("submit", async (e) => {

        e.preventDefault();

        message.innerText = "";

        const data = {

            name: form.name.value,

            email: form.email.value,

            phone: form.phone.value,

            address: form.address.value,

            password: form.password.value
        };

        console.log(data);

        try {

            const res = await fetch("/register", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(data)
            });

            const result = await res.json();

            console.log(result);

            if (res.ok) {

                message.style.color = "green";

                message.innerText =
                    "Đăng ký thành công!";

                form.reset();

            } else {

                message.style.color = "red";

                message.innerText =
                    result.message;
            }

        } catch (err) {

            console.log(err);

            message.style.color = "red";

            message.innerText =
                "Lỗi server!";
        }

    });

});