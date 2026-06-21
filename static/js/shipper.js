document.querySelectorAll(".accept-btn").forEach(btn => {

    btn.addEventListener("click", async () => {

        const id = btn.dataset.id;

        const res = await fetch(`/shipper/order/accept/${id}`);

        const data = await res.json();

        if (data.success) {
            alert("Nhận đơn thành công");

            // reload để cập nhật danh sách
            window.location.reload();
        } else {
            alert(data.message || "Lỗi");
        }
    });

});
document.querySelectorAll(".done-btn").forEach(btn => {
    btn.addEventListener("click", async () => {

        const id = btn.dataset.id;

        const res = await fetch(`/shipper/order/done/${id}`);
        const data = await res.json();

        if (data.success) {
            alert("Đã giao xong");
            location.reload();
        } else {
            alert("Lỗi");
        }
    });
});

document.querySelectorAll(".accept-btn").forEach(btn => {

    btn.addEventListener("click", async () => {

        const id = btn.dataset.id;

        const res = await fetch(`/shipper/order/accept/${id}`);

        const data = await res.json();

        if (data.success) {
            alert("Nhận đơn thành công");

            // reload để cập nhật danh sách
            window.location.reload();
        } else {
            alert(data.message || "Lỗi");
        }
    });

});
document.querySelectorAll(".done-btn").forEach(btn => {
    btn.addEventListener("click", async () => {

        const id = btn.dataset.id;

        const res = await fetch(`/shipper/order/done/${id}`);
        const data = await res.json();

        if (data.success) {
            alert("Đã giao xong");
            location.reload();
        } else {
            alert("Lỗi");
        }
    });
});

document.addEventListener("DOMContentLoaded", () => {

    document.querySelectorAll(".accept-btn").forEach(btn => {
        btn.addEventListener("click", async () => {

            const id = btn.dataset.id;

            const res = await fetch(`/shipper/order/accept/${id}`);
            const data = await res.json();

            if (data.success) {
                alert("Nhận đơn thành công");
                location.reload();
            } else {
                alert(data.message || "Lỗi");
            }

        });
    });


    document.querySelectorAll(".done-btn").forEach(btn => {
        btn.addEventListener("click", async () => {

            const id = btn.dataset.id;

            const res = await fetch(`/shipper/order/done/${id}`);
            const data = await res.json();

            if (data.success) {
                alert("Đã giao xong");
                location.reload();
            } else {
                alert("Lỗi");
            }

        });
    });

});

