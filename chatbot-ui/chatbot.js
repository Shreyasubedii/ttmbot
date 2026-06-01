const API_URL = "http://127.0.0.1:8000/chat";
const session_id = "user_" + Math.floor(Math.random() * 1000000);

function toggleChat() {
  const chat = document.getElementById("chatContainer");
  const isVisible = chat.style.display === "flex";
  chat.style.display = isVisible ? "none" : "flex";

  if (!isVisible) {
    // Show welcome message on first open
    const box = document.getElementById("chatBox");
    if (box.children.length === 0) {
      appendMessage(
        "bot",
        "Hi there! I'm TTM, your mental health support companion. How are you feeling today?",
      );
    }
  }
}

function appendMessage(role, text) {
  const box = document.getElementById("chatBox");
  const msg = document.createElement("div");

  msg.className = `message ${role}`;

  const isCrisis = text.includes("crisis") || text.includes("1660-01-11002");

  msg.innerHTML = `
    <div class="message-label">${role === "user" ? "You" : "TTM"}</div>
    <div class="message-content ${isCrisis ? "crisis-alert" : ""}">${text}</div>
  `;

  box.appendChild(msg);
  box.scrollTop = box.scrollHeight;
}

async function sendMessage() {
  const input = document.getElementById("userInput");
  const text = input.value.trim();
  if (!text) return;

  appendMessage("user", text);
  input.value = "";

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ session_id, query: text }),
    });

    const data = await res.json();
    appendMessage("bot", data.response);
  } catch (err) {
    appendMessage(
      "bot",
      "Sorry, I'm having trouble connecting. Please try again.",
    );
  }
}
