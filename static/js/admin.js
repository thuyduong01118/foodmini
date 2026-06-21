function approve(id) {
    fetch(`/admin/approve/${id}`, {
        method: "POST"
    })
    .then(res => res.json())
    .then(data => {
        alert("Đã duyệt");
        location.reload();
    })
    .catch(err => console.log(err));
}

function reject(id) {
    fetch(`/admin/reject/${id}`, {
        method: "POST"
    })
    .then(res => res.json())
    .then(data => {
        alert("Đã từ chối");
        location.reload();
    })
    .catch(err => console.log(err));
}