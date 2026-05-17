document.addEventListener("DOMContentLoaded", () => {

    const modal = document.getElementById("registerModal");

    const btn = document.getElementById("registerBtn");

    const closeBtn = document.getElementById("closeBtn");

    const form = document.getElementById("registerForm");

    const message = document.getElementById("registerMessage");

    // OPEN
    btn.onclick = () => {
        modal.style.display = "flex";
    };

    // CLOSE
    closeBtn.onclick = () => {
        modal.style.display = "none";
    };

    // SUBMIT
    form.addEventListener("submit", async (e) => {

        e.preventDefault();

        const data = {

            name: form.name.value,
            email: form.email.value,
            phone: form.phone.value,
            address: form.address.value,
            password: form.password.value
        };

        try {

            const res = await fetch("/register", {

                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(data)
            });

            const result = await res.json();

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