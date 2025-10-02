// src/js/app.js
// ========== NAV HAMBURGUESA ==========
const navToggle = document.createElement("button");
navToggle.classList.add("nav-toggle");
navToggle.innerHTML = "☰";
document.querySelector(".site-header").prepend(navToggle);

const siteNav = document.querySelector(".site-nav");

navToggle.addEventListener("click", () => {
  siteNav.classList.toggle("open");
});

// Cerrar menú al hacer clic en un enlace
document.querySelectorAll(".site-nav a").forEach(link => {
  link.addEventListener("click", () => {
    siteNav.classList.remove("open");
  });
});

// ========== CARRITO ==========
const cartToggle = document.querySelector(".cart-toggle");
const cartSidebar = document.querySelector(".cart-sidebar");
const closeCartBtn = document.querySelector(".close-cart");
const cartItemsList = document.querySelector(".cart-items");
const cartTotalEl = document.getElementById("cart-total");
const cartCountEl = document.querySelector(".cart-count");

let cart = [];

// Cargar carrito desde localStorage
function loadCart() {
  const storedCart = JSON.parse(localStorage.getItem("cart"));
  if (storedCart) {
    cart = storedCart;
    updateCart();
  }
}
loadCart();

// Guardar carrito en localStorage
function saveCart() {
  localStorage.setItem("cart", JSON.stringify(cart));
}

// Abrir / cerrar carrito
cartToggle?.addEventListener("click", () => {
  cartSidebar.classList.toggle("open");
});
closeCartBtn?.addEventListener("click", () => {
  cartSidebar.classList.remove("open");
});

// Actualizar contador de carrito
function updateCartCount() {
  const count = cart.reduce((acc, item) => acc + item.qty, 0);
  cartCountEl.textContent = count;
}

// Función para actualizar el carrito (sidebar)
function updateCart() {
  cartItemsList.innerHTML = "";
  let total = 0;

  cart.forEach((item, index) => {
    total += item.price * item.qty;

    const li = document.createElement("li");
    li.innerHTML = `
      <span>${item.name} - $${item.price.toLocaleString()}</span>
      <div>
        <button class="decrease">➖</button>
        <span>${item.qty}</span>
        <button class="increase">➕</button>
        <button class="remove-item">❌</button>
      </div>
    `;

    // Botones de cada item
    const decreaseBtn = li.querySelector(".decrease");
    const increaseBtn = li.querySelector(".increase");
    const removeBtn = li.querySelector(".remove-item");

    decreaseBtn.addEventListener("click", () => {
      if (item.qty > 1) {
        item.qty--;
      } else {
        cart.splice(index, 1);
        li.classList.add("fade-out");
      }
      updateCart();
    });

    increaseBtn.addEventListener("click", () => {
      item.qty++;
      updateCart();
    });

    removeBtn.addEventListener("click", () => {
      cart.splice(index, 1);
      li.classList.add("fade-out");
      updateCart();
    });

    cartItemsList.appendChild(li);
  });

  cartTotalEl.textContent = total.toLocaleString();
  updateCartCount();
  saveCart();
}

// Botones "Agregar al carrito"
document.querySelectorAll(".add-to-cart").forEach(btn => {
  btn.addEventListener("click", () => {
    const name = btn.dataset.name;
    const price = parseInt(btn.dataset.price);

    // Buscar si ya existe en el carrito
    const item = cart.find(i => i.name === name);
    if (item) {
      item.qty++;
    } else {
      cart.push({ name, price, qty: 1 });
    }

    // Animación simple al agregar
    btn.classList.add("added");
    setTimeout(() => btn.classList.remove("added"), 300);

    updateCart();
  });
});

// ========== CHECKOUT POR WHATSAPP ==========
const checkoutBtn = document.querySelector(".checkout-btn");

checkoutBtn?.addEventListener("click", () => {
  if (cart.length === 0) {
    alert("Tu carrito está vacío 🛒");
    return;
  }

  const telefono = checkoutBtn.dataset.telefono;
  let mensaje = "Hola, quiero hacer un pedido:%0A";

  cart.forEach(item => {
    mensaje += `- ${item.name} x${item.qty} = $${(item.price * item.qty).toLocaleString()}%0A`;
  });

  const total = cart.reduce((acc, item) => acc + item.price * item.qty, 0);
  mensaje += `%0ATotal: $${total.toLocaleString()}`;

  const url = `https://wa.me/${telefono}?text=${mensaje}`;
  window.open(url, "_blank");
});
