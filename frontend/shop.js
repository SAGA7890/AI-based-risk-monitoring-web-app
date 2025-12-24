const token = localStorage.getItem("jwt");
let actionCount = 0;
let cartCount = 0;

if (!token) {
  window.location.href = "login.html";
}

// Page load
sendAction("page_load");

function addToCart(productName) {
  cartCount++;
  actionCount++;

  document.getElementById("cartCount").innerText = cartCount;

  sendAction("add_to_cart_" + productName);
}

function checkout() {
  actionCount++;
  sendAction("checkout_attempt");
}

// Common logger
function sendAction(actionName) {
  fetch("http://127.0.0.1:5000/log", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": "Bearer " + token
    },
    body: JSON.stringify({
      action: actionName,
      action_count: actionCount,
      new_ip: false
    })
  })
  .then(res => res.json())
  .then(data => {
    document.getElementById("out").innerText =
      JSON.stringify(data, null, 2);

    const box = document.getElementById("threatBox");
    if (!box) return;

    if (data.risk_level === "LOW") {
      box.innerText = "Threat Status: LOW";
      box.style.background = "#d4edda";
      box.style.color = "#155724";
    } else if (data.risk_level === "MEDIUM") {
      box.innerText = "Threat Status: MEDIUM";
      box.style.background = "#fff3cd";
      box.style.color = "#856404";
    } else {
      box.innerText = "Threat Status: HIGH";
      box.style.background = "#f8d7da";
      box.style.color = "#721c24";
    }
  });
}

function logout() {
  localStorage.removeItem("jwt");
  window.location.href = "login.html";
}
