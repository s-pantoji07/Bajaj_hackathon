
import { useState } from "react";
import { sendMessage } from "../services/chatService";

const useChat = () => {
    const [messages, setMessages] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    const sendChatMessage = async (message) => {
        const trimmedMessage = message.trim();

        if (!trimmedMessage || loading) {
            return;
        }

        setError(null);

        // Add user message immediately
        const userMessage = {
            id: Date.now(),
            role: "user",
            content: trimmedMessage,
        };

        setMessages((prev) => [
            ...prev,
            userMessage,
        ]);

        setLoading(true);

        try {
            const data = await sendMessage(trimmedMessage);

            const assistantMessage = {
                id: Date.now() + 1,
                role: "assistant",
                content: data.answer,
            };

            setMessages((prev) => [
                ...prev,
                assistantMessage,
            ]);

        } catch (err) {
            console.error("Chat error:", err);

            setError(
                err.response?.data?.detail ||
                "Unable to connect to the assistant."
            );

            const errorMessage = {
                id: Date.now() + 1,
                role: "assistant",
                content:
                    "Sorry, I couldn't process your request right now. Please try again.",
                isError: true,
            };

            setMessages((prev) => [
                ...prev,
                errorMessage,
            ]);

        } finally {
            setLoading(false);
        }
    };

    const clearChat = () => {
        setMessages([]);
        setError(null);
    };

    return {
        messages,
        loading,
        error,
        sendChatMessage,
        clearChat,
    };
};

export default useChat;

