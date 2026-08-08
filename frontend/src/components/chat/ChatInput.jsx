
import { useState } from "react";

const ChatInput = ({ onSend, loading }) => {
    const [input, setInput] = useState("");

    const handleSubmit = (event) => {
        event.preventDefault();

        if (!input.trim() || loading) {
            return;
        }

        onSend(input);
        setInput("");
    };

    const handleKeyDown = (event) => {
        if (event.key === "Enter" && !event.shiftKey) {
            event.preventDefault();
            handleSubmit(event);
        }
    };

    return (
        <div className="border-t border-gray-200 bg-white px-4 py-4 sm:px-6">
            <form
                onSubmit={handleSubmit}
                className="mx-auto flex max-w-4xl items-end gap-3"
            >
                <textarea
                    value={input}
                    onChange={(event) => setInput(event.target.value)}
                    onKeyDown={handleKeyDown}
                    disabled={loading}
                    rows={1}
                    placeholder="Ask about loans or mutual funds..."
                    className="max-h-32 min-h-[48px] flex-1 resize-none rounded-2xl border border-gray-300 px-4 py-3 text-sm outline-none transition focus:border-black focus:ring-1 focus:ring-black disabled:bg-gray-100"
                />

                <button
                    type="submit"
                    disabled={!input.trim() || loading}
                    className="flex h-12 w-12 shrink-0 items-center justify-center rounded-full bg-black text-white transition hover:bg-gray-800 disabled:cursor-not-allowed disabled:bg-gray-300"
                >
                    <svg
                        xmlns="http://www.w3.org/2000/svg"
                        viewBox="0 0 24 24"
                        fill="none"
                        stroke="currentColor"
                        strokeWidth="2"
                        className="h-5 w-5"
                    >
                        <path
                            strokeLinecap="round"
                            strokeLinejoin="round"
                            d="M5 12h14M13 6l6 6-6 6"
                        />
                    </svg>
                </button>
            </form>

            <p className="mx-auto mt-2 max-w-4xl text-center text-xs text-gray-400">
                Bajaj Finserv AI Assistant can make mistakes. Verify important financial information.
            </p>
        </div>
    );
};

export default ChatInput;

