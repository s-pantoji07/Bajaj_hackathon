
const suggestions = [
    "What mutual funds are available?",
    "Tell me about the Large Cap Fund",
    "What is the ELSS Tax Saver Fund?",
    "What loan options are available?",
];

const SuggestionCards = ({ onSelect }) => {
    return (
        <div className="grid w-full max-w-2xl grid-cols-1 gap-3 sm:grid-cols-2">
            {suggestions.map((suggestion) => (
                <button
                    key={suggestion}
                    onClick={() => onSelect(suggestion)}
                    className="rounded-xl border border-gray-200 bg-white p-4 text-left text-sm text-gray-700 transition hover:border-gray-400 hover:bg-gray-50"
                >
                    {suggestion}
                </button>
            ))}
        </div>
    );
};

export default SuggestionCards;

