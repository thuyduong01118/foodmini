document.addEventListener("DOMContentLoaded", () => {

    // ======================
    // CHART
    // ======================
    const ctx = document.getElementById("revenueChart");

    if (ctx) {
        new Chart(ctx, {
            type: "line",
            data: {
                labels: ["T2", "T3", "T4", "T5", "T6", "T7", "CN"],
                datasets: [{
                    label: "Doanh thu",
                    data: revenueData,
                    borderColor: "#ff4d4f",
                    tension: 0.3
                }]
            }
        });
    }

    // ======================
    // TOGGLE FOOD (AJAX)
    // ======================
    document.querySelectorAll(".toggle-btn").forEach(btn => {

        btn.addEventListener("click", () => {

            const id = btn.dataset.id;

            fetch(`/vendor/food/toggle/${id}`)
                .then(res => res.text())
                .then(() => {

                    // đổi UI nhanh không reload
                    const row = btn.closest("tr");
                    const status = row.querySelector("span");

                    if (status.classList.contains("active")) {
                        status.classList.remove("active");
                        status.classList.add("inactive");
                        status.innerText = "OFF";
                    } else {
                        status.classList.remove("inactive");
                        status.classList.add("active");
                        status.innerText = "ON";
                    }

                });

        });

    });

});