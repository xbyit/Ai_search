import json
import re
import requests
from config import config

session = requests.Session()


def _parse_llm_json(raw_text: str) -> dict | list:
    cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_text.strip())
    return json.loads(cleaned)


def search_web(query: str) -> dict:
    try:
        response = session.get(
            config.SEARCH_API_URL,
            params={"q": query},
            timeout=config.REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {"error": f"Search request failed: {e}"}


def web_ai(urls: list[str] | str, query: str = "", use_search: bool = True) -> dict | list:
    serialized_urls = urls if isinstance(urls, str) else json.dumps(urls)
    search_context = ""

    if query.strip() and use_search:
        search_data = search_web(query)
        if "error" not in search_data:
            search_context = f"\nSearch context: {json.dumps(search_data)}"

    topic_instruction = (
        f"based on the topic: {query}"
        if query.strip()
        else "by inferring the main topic yourself"
    )

    prompt = (
        f"Arrange the following JSON list of links {topic_instruction}. "
        "Return ONLY valid JSON.\n"
        f"URLs: {serialized_urls}"
        f"{search_context}"
    )

    try:
        response = session.get(
            config.AI_API_URL,
            params={"text": prompt},
            timeout=config.REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        return _parse_llm_json(response.text)

    except json.JSONDecodeError:
        return {
            "error": "AI response was not valid JSON",
            "raw_response": response.text if config.DEBUG else None,
        }
    except requests.RequestException as e:
        return {"error": f"AI request failed: {e}"}
