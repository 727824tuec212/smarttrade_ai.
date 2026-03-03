from agent.event_agent import EventAgent
from agent.sentiment_agent import SentimentAgent
from utils.text_preprocessing import clean_text, remove_stopwords


def load_news():
    with open("data/sample_news.txt", "r") as file:
        return file.read()


def main():
    print("SMARTTRADE AI - Multi Agent Demo\n")

    # Load news
    news = load_news()
    print("Original News:\n", news)

    # Preprocess
    cleaned = clean_text(news)
    processed_text = remove_stopwords(cleaned)

    print("\nProcessed Text:\n", processed_text)

    # Initialize agents
    event_agent = EventAgent()
    sentiment_agent = SentimentAgent()

    # Run agents
    event_result = event_agent.analyze(processed_text)
    sentiment_result = sentiment_agent.analyze(processed_text)

    print("\n--- Event Agent Output ---")
    print(event_result)

    print("\n--- Sentiment Agent Output ---")
    print(sentiment_result)

    # Final Decision
    print("\n--- Final Combined Insight ---")

    if sentiment_result["sentiment"] == "Positive":
        print("Overall Market Signal: BUY / BULLISH")
    elif sentiment_result["sentiment"] == "Negative":
        print("Overall Market Signal: SELL / BEARISH")
    else:
        print("Overall Market Signal: HOLD / NEUTRAL")


if __name__ == "__main__":
    main()