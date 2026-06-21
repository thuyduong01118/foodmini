document.querySelector("form").addEventListener("submit", async function (e) {
    e.preventDefault();

    const message = document.getElementById("message");

    const data = {
        fullname: document.querySelector("[name='fullname']").value,
        email: document.querySelector("[name='email']").value,
        password: document.querySelector("[name='password']").value,
        phone: document.querySelector("[name='phone']").value,
        address: document.querySelector("[name='address']").value,
        restaurant_name: document.querySelector("[name='restaurant_name']").value
    };

    try {
        const res = await fetch("/vendor/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        });

        const result = await res.json();

        console.log("STATUS:", res.status);
        console.log("RESULT:", result);

        message.innerText = result.message;

        if (res.status === 201) {
            message.className = "text-center font-bold mt-3 text-green-600";

            setTimeout(() => {
                window.location.href = "/vendor/home";
            }, 2000);

        } else {
            message.className = "text-center font-bold mt-3 text-red-600";
        }

    } catch (err) {
        console.error("FETCH ERROR:", err);

        message.innerText = "Không kết nối được server";
        message.className = "text-center font-bold mt-3 text-red-600";
    }
});