async function fetchBotResponse(setMessages, messages, isSpeaking) {
  try {
    // console.log({ "modelName": "qwen2.5:3b-instruct", Messages: messages })
    const response = await fetch("http://localhost:8000/api/Chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        modelName: "qwen2.5:3b-instruct",
        Messages: messages,
        isSpeaking: isSpeaking,
      }),
    });
    const data = await response.json();
    console.log(data.reply);
    if (data && data.reply) {
      setMessages((prev) => [
        ...prev,
        { content: data.reply, role: "assistant" },
      ]);
    }
  } catch (error) {
    console.error("Error fetching bot response:", error);
  }
}

export { fetchBotResponse };
