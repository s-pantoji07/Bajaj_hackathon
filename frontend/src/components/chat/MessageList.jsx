
import MessageBubble from "./MessageBubble";

const MessageList = ({ messages, loading }) => {
    return (
        <div className="flex-1 overflow-y-auto px-4 py-6 sm:px-6">
            <div className="mx-auto flex max-w-4xl flex-col gap-4">

                {messages.map((message) => (
                    <MessageBubble
                        key={message.id}
                        message={message}
                    />
                ))}

                {loading && (
                    <div className="flex justify-start">
                        <div className="rounded-2xl rounded-bl-md bg-gray-100 px-4 py-3">
                            <div className="flex items-center gap-1">
                                <span className="h-2 w-2 animate-bounce rounded-full bg-gray-400" />
                                <span
                                    className="h-2 w-2 animate-bounce rounded-full bg-gray-400"
                                    style={{
                                        animationDelay: "150ms",
                                    }}
                                />
                                <span
                                    className="h-2 w-2 animate-bounce rounded-full bg-gray-400"
                                    style={{
                                        animationDelay: "300ms",
                                    }}
                                />
                            </div>
                        </div>
                    </div>
                )}

            </div>
        </div>
    );
};

export default MessageList;

