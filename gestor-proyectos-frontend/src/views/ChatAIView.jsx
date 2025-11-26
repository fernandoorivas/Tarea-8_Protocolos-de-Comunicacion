import React, { useState } from "react";
import { askAI } from "../api/client";

export default function ChatAIView() {
  const [messages, setMessages] = useState([
    { sender: "ai", text: "Hola, soy tu asistente. ¿En qué te puedo ayudar con tu proyecto?" }
  ]);
  const [input, setInput] = useState("");

  async function sendMessage() {
    if (!input.trim()) return;

    // Mensaje del usuario
    const userMsg = { sender: "user", text: input };
    setMessages(prev => [...prev, userMsg]);

    // Llamar a la IA
    const res = await askAI(input);

    // Mensaje de la IA
    const aiMsg = { sender: "ai", text: res.answer };
    setMessages(prev => [...prev, aiMsg]);

    setInput("");
  }

  return (
    <div className="chat-view">
      <h2>Chat IA</h2>

      <div className="chat-box">
        {messages.map((m, i) => (
          <div key={i} className={`msg ${m.sender}`}>
            <p>
              <strong><em>
                {m.sender === "user" ? "Tú:" : "Respuesta:"}
              </em></strong>{" "}
              {m.text}
            </p>
          </div>
        ))}
      </div>

      <div className="chat-input">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Escribe tu pregunta..."
        />
        <button onClick={sendMessage}>Enviar</button>
      </div>
    </div>
  );
}
