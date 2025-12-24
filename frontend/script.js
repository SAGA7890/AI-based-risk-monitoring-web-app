const token = localStorage.getItem("jwt");
console.log("JWT TOKEN:", token);

if (!token) {
  alert("No token found. Please login again.");
  window.location.href = "login.html";
}

function sendLog() {
  fetch("http://127.0.0.1:5000/log", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + token
    },
    body: JSON.stringify({
      action: "page_access",
      action_count: 12,
      new_ip: true
    })
  })
  .then(res => res.json())
  .then(data => {
    console.log("LOG RESPONSE:", data);
    document.getElementById("out").innerText =
      JSON.stringify(data, null, 2);
  })
  .catch(err => console.error(err));
}

function getLogs() {
  fetch("http://127.0.0.1:5000/logs", {
    headers: {
      "Authorization": "Bearer " + token
    }
  })
  .then(res => res.json())
  .then(data => {
    console.log("LOGS RESPONSE:", data);
    document.getElementById("out").innerText =
      JSON.stringify(data, null, 2);
  })
  .catch(err => console.error(err));
}
function logout() {
  localStorage.removeItem("jwt");
  window.location.href = "login.html";
}
