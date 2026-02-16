from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
import uvicorn
import os

app = FastAPI()

HTML_CONTENT = """
<!DOCTYPE html>
<html>
<head>
    <title>Simple Chat Agent</title>
    <style>
        body { font-family: sans-serif; display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100vh; margin: 0; background-color: #f4f4f9; }
        #chat-container { width: 400px; background: white; padding: 20px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
        #messages { height: 300px; overflow-y: auto; border: 1px solid #ddd; padding: 10px; margin-bottom: 10px; border-radius: 4px; }
        input { width: calc(100% - 22px); padding: 10px; margin-bottom: 10px; border: 1px solid #ddd; border-radius: 4px; }
        button { width: 100%; padding: 10px; background-color: #007bff; color: white; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background-color: #0056b3; }
        .user { text-align: right; color: #007bff; margin: 5px 0; }
        .agent { text-align: left; color: #333; margin: 5px 0; font-weight: bold; }
    </style>
</head>
<body>
    <div id="chat-container">
        <h2>Chat with Agent</h2>
        <div id="messages"></div>
        <input type="text" id="userInput" placeholder="Type a message..." onkeypress="if(event.key === 'Enter') sendMessage()">
        <button onclick="sendMessage()">Send</button>
    </div>

    <script>
        const messagesDiv = document.getElementById('messages');
        const userInput = document.getElementById('userInput');

        function appendMessage(role, text) {
            const msg = document.createElement('div');
            msg.className = role;
            msg.innerText = (role === 'agent' ? 'Agent: ' : 'You: ') + text;
            messagesDiv.appendChild(msg);
            messagesDiv.scrollTop = messagesDiv.scrollHeight;
        }

        async function sendMessage() {
            const text = userInput.value.trim();
            if (!text) return;
            
            appendMessage('user', text);
            userInput.value = '';

            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: text })
                });
                const data = await response.json();
                appendMessage('agent', data.response);
            } catch (error) {
                appendMessage('agent', 'Error connecting to server.');
            }
        }
    </script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def read_root():
    return HTML_CONTENT

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = data.get("message", "").lower()
    
    if "hello" in user_message or "hi" in user_message:
        response = "Hello! I am your simple chat agent. How can I help you today?"
    elif "how are you" in user_message:
        response = "I'm doing great, thank you for asking! I'm running on Render."
    elif "who are you" in user_message:
        response = "I am a simple agent created by Twin to demonstrate hosting on Render."
    else:
        response = f"I received your message: '{user_message}'. I'm still learning, but I'm here to chat!"
    
    return {"response": response}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
