
const MessageBubble = ({ message }) => {
    const isUser = message.role === "user";

    return (
        <div
            className={`flex w-full ${
                isUser ? "justify-end" : "justify-start"
            }`}
        >
            <div
                className={`max-w-[80%] rounded-2xl px-4 py-3 text-sm leading-6 ${
                    isUser
                        ? "rounded-br-md bg-black text-white"
                        : message.isError
                        ? "rounded-bl-md bg-red-50 text-red-700 border border-red-100"
                        : "rounded-bl-md bg-gray-100 text-gray-800"
                }`}
            >
                <div className="whitespace-pre-wrap">
                    {message.content}
                </div>
            </div>
        </div>
    );
};

export default MessageBubble;

