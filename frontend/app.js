const apiUrl = "http://127.0.0.1:8000/mensajes/enviar";

const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const statusText = document.getElementById("status");

sendBtn.addEventListener("click", enviarMensaje);
userInput.addEventListener("keypress", (e) => {
  if (e.key === "Enter") enviarMensaje();
});

async function enviarMensaje() {
  const message = userInput.value.trim();
  if (!message) return;

  agregarMensaje("user", message);
  userInput.value = "";
  statusText.textContent = "";

  try {
    const response = await fetch(apiUrl, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });

    if (!response.ok) {
      throw new Error(`Error ${response.status}: ${response.statusText}`);
    }

    const data = await response.json();
    const reply = data.respuesta || data.response || "(Sin respuesta)";
    agregarMensaje("bot", reply);

  } catch (error) {
    console.error("❌ Error:", error);
    statusText.textContent = "⚠️ Error al conectar con el servidor.";
  }
}

function agregarMensaje(tipo, texto) {
  const msg = document.createElement("div");
  msg.classList.add("message", tipo === "user" ? "user" : "bot");
  msg.textContent = texto;
  chatBox.appendChild(msg);
  chatBox.scrollTop = chatBox.scrollHeight;
}
