function getCSRFToken() {
    let cookieValue = null;
    const cookies = document.cookie.split(';');
    for (let cookie of cookies) {
        cookie = cookie.trim();
        if (cookie.startsWith("csrftoken=")) {
            cookieValue = cookie.substring("csrftoken=".length);
            break;
        }
    }
    return cookieValue;
}

function sendMessage() {
    const input = document.getElementById("user-input");
    const message = input.value;
    if (!message.trim()) return;

    const chatBox = document.getElementById("chat-box");

    // Show user message
    chatBox.innerHTML += `<div class="user"><b>You:</b> ${message}</div>`;

    // Show animated bot typing
    const typingDiv = document.createElement("div");
    typingDiv.className = "bot typing";
    typingDiv.innerHTML = `<b>Bot:</b> 
                            <span class="typing-dot"></span>
                            <span class="typing-dot"></span>
                            <span class="typing-dot"></span>`;
    chatBox.appendChild(typingDiv);
    chatBox.scrollTop = chatBox.scrollHeight;

    // Send message to backend
    fetch("/send/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCSRFToken()
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        // Remove typing
        typingDiv.remove();

        // Show bot reply
        chatBox.innerHTML += `<div class="bot"><b>Bot:</b> ${data.bot}</div>`;
        chatBox.scrollTop = chatBox.scrollHeight; // Auto scroll
    });

    input.value = "";
}
