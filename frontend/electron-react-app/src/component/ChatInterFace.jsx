
import { useState, useRef, useEffect } from 'react'



function ChatInterFace() {
  const [messages, setMessages] = useState([
    { text: 'Hello! How can I help you?', sender: 'bot' }
  ])

  const [input, setInput] = useState('')
  const bottomRef = useRef(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages])

  function sendMessage() {
    if (!input.trim()) return

    const message = input.trim()

    setMessages(prev=> [
      ...prev,
      { text: message, sender: 'user' },
      { text: 'This is a bot response.', sender: 'bot' }
    ])

    setInput('')
  }

  return (
    <div className="h-screen bg-slate-950 text-white flex flex-col">

      {/* Header */}
      <header className="p-4 border-b border-slate-800">
        <h1 className="text-xl font-semibold">PenGin Assistant</h1>
        <p className="text-sm text-slate-400">Online</p>
      </header>

      {/* Messages */}
      <main className="flex-1 overflow-y-auto p-5 space-y-4">

        {messages.map((msg, index) => (
          <div
            key={index}
            className={`flex ${
              msg.sender === 'user'
                ? 'justify-end'
                : 'justify-start'
            }`}
          >
            <div
              className={`max-w-[75%] rounded-2xl px-4 py-3 ${
                msg.sender === 'user'
                  ? 'bg-blue-600'
                  : 'bg-slate-800'
              }`}
            >
              {msg.text}
            </div>
          </div>
        ))}

        <div ref={bottomRef} />

      </main>

      {/* Input */}
      <footer className="p-4 border-t border-slate-800">
        <div className="flex gap-3 max-w-4xl mx-auto">

          <input
            type="text"
            value={input}
            onChange={e => setInput(e.target.value)}
            onKeyDown={e => e.key === 'Enter' && sendMessage()}
            placeholder="Type your message..."
            className="flex-1 bg-slate-800 rounded-xl px-4 py-3 outline-none focus:ring-2 focus:ring-blue-500"
          />

          <button
            onClick={sendMessage}
            className="bg-blue-600 hover:bg-blue-700 px-6 rounded-xl"
          >
            Send
          </button>

        </div>
      </footer>

    </div>
  )
}

export default ChatInterFace
