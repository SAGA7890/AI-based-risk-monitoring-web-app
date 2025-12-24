const token = localStorage.getItem("jwt");

if (!token) {
  window.location.href = "login.html";
}

fetch("http://127.0.0.1:5000/logs", {
  headers: {
    "Authorization": "Bearer " + token
  }
})
.then(res => res.json())
.then(data => {
  const tbody = document.querySelector("#logTable tbody");

  data.forEach(log => {
    const row = document.createElement("tr");

    log.forEach(col => {
      const td = document.createElement("td");
      td.innerText = col;
      row.appendChild(td);
    });

    tbody.appendChild(row);
  });
})
.catch(err => console.error(err));

function logout() {
  localStorage.removeItem("jwt");
  window.location.href = "login.html";
}
