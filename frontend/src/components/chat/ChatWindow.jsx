
import ChatHeader from "./ChatHeader";
import MessageList from "./MessageList";
import ChatInput from "./ChatInput";
import SuggestionCards from "./SuggestionCards";

import useChat from "../../hooks/useChat";


const ChatWindow = () => {

    const {
        messages,
        loading,
        sendChatMessage,
        clearChat,
    } = useChat();


    const handleSuggestion = (suggestion) => {
        sendChatMessage(suggestion);
    };


    const isEmpty = messages.length === 0;


    return (
        <div className="flex h-screen flex-col bg-white">

            <ChatHeader
                onClear={clearChat}
            />


            {isEmpty ? (

                <div className="flex flex-1 flex-col items-center justify-center px-4">

                    <div className="mb-8 text-center">

                        <div className="mx-auto mb-5 flex h-16 w-16 items-center justify-center rounded-2xl bg-black text-xl font-bold text-white">
                            B
                        </div>

                        <h2 className="text-2xl font-semibold tracking-tight text-gray-900 sm:text-3xl">
                            How can I help you?
                        </h2>

                        <p className="mt-2 text-sm text-gray-500">
                            Ask me about Bajaj Finserv loans and mutual funds.
                        </p>

                    </div>


                    <SuggestionCards
                        onSelect={handleSuggestion}
                    />

                </div>

            ) : (

                <MessageList
                    messages={messages}
                    loading={loading}
                />

            )}


            <ChatInput
                onSend={sendChatMessage}
                loading={loading}
            />

        </div>
    );
};


export default ChatWindow;

