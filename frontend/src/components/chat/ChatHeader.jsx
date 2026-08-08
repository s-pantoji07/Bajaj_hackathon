
const ChatHeader = ({ onClear }) => {
    return (
        <header className="flex items-center justify-between border-b border-gray-200 bg-white px-4 py-4 sm:px-6">
            <div className="flex items-center gap-3">

                <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-black text-sm font-bold text-white">
                    B
                </div>

                <div>
                    <h1 className="text-sm font-semibold text-gray-900">
                        Bajaj Finserv AI
                    </h1>

                    <div className="flex items-center gap-2">
                        <span className="h-2 w-2 rounded-full bg-green-500" />
                        <span className="text-xs text-gray-500">
                            AI Assistant
                        </span>
                    </div>
                </div>

            </div>

            <button
                onClick={onClear}
                className="rounded-lg px-3 py-2 text-xs font-medium text-gray-500 transition hover:bg-gray-100 hover:text-gray-900"
            >
                New chat
            </button>
        </header>
    );
};

export default ChatHeader;

