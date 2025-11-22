from flask import Flask, render_template_string, request
from openai import OpenAI
import os

# Initialize OpenAI client using your API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = Flask(__name__)

# HTML template for chat interface
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>LLM Web Chatbot</title>
    <style>
        body { font-family: Arial; background: #f0f0f0; padding: 40px; }
        .chatbox { background: white; padding: 20px; border-radius: 10px; max-width: 500px; margin: auto; }
        input { width: 80%; padding: 8px; }
        button { padding: 8px 12px; }
        .user { color: blue; }
        .bot { color: green; }
    </style>
</head>
<body>
    <div class="chatbox">
        <h2>💬 LLM Python Chatbot</h2>
        <form method="post">
            <input type="text" name="user_input" placeholder="Type something..." autofocus required>
            <button type="submit">Send</button>
        </form>
        {% if conversation %}
            {% for msg in conversation %}
                <p class="{{ msg.role }}"><b>{{ msg.role.capitalize() }}:</b> {{ msg.content }}</p>
            {% endfor %}
        {% endif %}
    </div>
</body>
</html>
"""

# Keep conversation in memory
conversation_history = []

@app.route("/", methods=["GET", "POST"])
def chat():
    global conversation_history
    user_input = ""
    
    if request.method == "POST":
        user_input = request.form["user_input"]
        conversation_history.append({"role": "user", "content": user_input})

        # Send conversation to LLM
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # or "gpt-4o", "gpt-5" depending on access
            messages=conversation_history
        )

        bot_reply = response.choices[0].message.content
        conversation_history.append({"role": "assistant", "content": bot_reply})

    return render_template_string(HTML, conversation=conversation_history)

if __name__ == "__main__":
    app.run(debug=True)
