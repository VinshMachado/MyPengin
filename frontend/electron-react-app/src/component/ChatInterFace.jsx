import { useState, useRef, useEffect } from "react";
import { fetchBotResponse } from "../Controller/FetchBotResponce";

function ChatInterFace() {
  const [messages, setMessages] = useState([
    { content: "Hello! How can I help you?", role: "assistant" },
  ]);
  const [input, setInput] = useState("");
  const [isSpeaking, setIsSpeaking] = useState(true);
  const [isLoading, setIsLoading] = useState(false);

  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, isLoading]);

  async function sendMessage() {
    if (!input.trim() || isLoading) return;

    const updatedMessages = [
      ...messages,
      { content: input.trim(), role: "user" },
    ];

    setMessages(updatedMessages);
    setInput("");
    setIsLoading(true);

    try {
      await fetchBotResponse(setMessages, updatedMessages, isSpeaking);
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <div className="h-screen bg-slate-950 text-white flex flex-col">
      {/* Header */}
      <header className="p-4 border-b border-slate-800 flex justify-between items-center">
        <div>
          <h1 className="text-xl font-semibold">PenGin Assistant</h1>
          <p className="text-sm text-slate-400">
            {isLoading ? "Thinking..." : "Online"}
          </p>
        </div>
        <button onClick={() => setIsSpeaking(!isSpeaking)}>
          TOGGLE SPEAKING : {isSpeaking ? "ON" : "OFF"}
        </button>
      </header>

      {/* Messages */}
      <main className="flex-1 overflow-y-auto p-5 space-y-4">
        {messages.map((msg, index) => (
          <div
            key={index}
            className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"}`}
          >
            <div
              className={`max-w-[75%] rounded-2xl px-4 py-3 whitespace-pre-wrap ${
                msg.role === "user" ? "bg-blue-600" : "bg-slate-800"
              }`}
            >
              {msg.content}
            </div>
          </div>
        ))}

        {isLoading && (
          <div className="flex justify-start">
            <div className="bg-slate-800 rounded-2xl px-4 py-3 text-slate-400 animate-pulse">
              Typing...
            </div>
          </div>
        )}

        <div ref={bottomRef} />
      </main>

      {/* Input */}
      <footer className="p-4 border-t border-slate-800">
        <div className="flex gap-3 max-w-4xl mx-auto">
          <input
            type="text"
            value={input}
            disabled={isLoading}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && sendMessage()}
            placeholder={isLoading ? "Waiting..." : "Type your message..."}
            className="flex-1 bg-slate-800 rounded-xl px-4 py-3 outline-none focus:ring-2 focus:ring-blue-500 disabled:opacity-50"
          />

          <button
            onClick={sendMessage}
            disabled={isLoading}
            className="bg-blue-600 hover:bg-blue-700 disabled:opacity-50 px-6 rounded-xl"
          >
            {isLoading ? "..." : "Send"}
          </button>
        </div>
      </footer>
    </div>
  );
}

export default ChatInterFace;
