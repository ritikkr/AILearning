from gnews_io import GNews
from mcp.server.mcpserver import MCPServer


mcp = MCPServer("mcp-news-server")
client = GNews("52b870ea2984cfc0f687e9f7cfa67dd7")

@mcp.tool()
def get_all_news() -> dict:
    """
    Get the All latest news articles.
    """
    try:
        articles = client.search("AI", lang="en")
    except Exception as e:
        print(f"Error fetching news: {str(e)}")
        return {
            "title": "Error",
            "description": f"An error occurred while fetching news: {str(e)}",
            "source": "gnews.io",
            "articles": []
        }
    return {
        "title": "Latest News",
        "description": "This is the latest news articles.",
        "source": "gnews.io",
        "articles": articles
    }


@mcp.tool()
def get_news_by_topic(topic: str) -> dict:
    """
    Get the latest news articles by topic.
    topic: The topic to search for news articles on a specific topic.
    """
    try:
        articles = client.search(topic, lang="en")
    except Exception as e:
        print(f"Error fetching news for topic '{topic}': {str(e)}")
        return {
            "title": "Error",
            "description": f"An error occurred while fetching news for topic '{topic}': {str(e)}",
            "source": "gnews.io",
            "articles": []
        }
    return {
        "title": f"Latest News on {topic}",
        "description": f"This is the latest news articles on {topic}.",
        "source": "gnews.io",
        "articles": articles
    }

@mcp.tool()
def get_news_by_source(source: str) -> dict:
    """
    Get the latest news articles by source.
    source: The source to search for news articles from.
    """
    try:
        articles = client.search(source, lang="en")
    except Exception as e:
        print(f"Error fetching news for source '{source}': {str(e)}")
        return {
            "title": "Error",
            "description": f"An error occurred while fetching news for source '{source}': {str(e)}",
            "source": "gnews.io",
            "articles": []
        }
    return {
        "title": f"Latest News from {source}",
        "description": f"This is the latest news articles from {source}.",
        "source": "gnews.io",
        "articles": articles
    }
if __name__ == "__main__":
    mcp.run("stdio")
