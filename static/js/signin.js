const signinForm = document.getElementById("signinForm");

signinForm.addEventListener("submit", async function(e){

    e.preventDefault();

    const formData = new FormData(signinForm);

    const data = {
        phone: formData.get("phone"),
        password: formData.get("password")
    };

    const response = await fetch("/signin-user", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify(data)
    });

    const result = await response.json();

    const message = document.getElementById("signinMessage");

    if(response.ok){

        message.style.color = "green";
        message.innerText = result.message;

        setTimeout(() => {

            window.location.href = "/";

        }, 1000);

    }else{

        message.style.color = "red";
        message.innerText = result.message;
    }

});