import json
import re
import requests
from config import config

API_URL = getattr(
    config,
    "AI_API_URL",
    "https://dev-pycodz-blackbox.pantheonsite.io/DEvZ44d/deepseek.php",
)


def web_ai(urls: list[str] | str, query: str = "", timeout: int = 30) -> dict:
    serialized_urls = urls if isinstance(urls, str) else json.dumps(urls)
    topic_instruction = (
        f"based on the topic: {query}"
        if query.strip()
        else "by inferring the main topic yourself"
    )

    prompt = (
        "Arrange the following JSON list of links using search "
        f"{topic_instruction}. Return ONLY valid JSON.\n\n"
        f"URLs: {serialized_urls}"
    )

    try:
        response = requests.get(
            API_URL,
            params={"text": prompt},
            timeout=timeout,
        )
        response.raise_for_status()

        # Strip markdown code fences if the LLM wraps its JSON output
        raw_text = re.sub(
            r"^```(?:json)?\s*|\s*```$", "", response.text.strip()
        )
        return json.loads(raw_text)

    except json.JSONDecodeError:
        return {
            "error": "Response was not valid JSON",
            "raw_response": response.text,
        }
    except requests.RequestException as e:
        return {"error": f"Request failed: {e}"}
