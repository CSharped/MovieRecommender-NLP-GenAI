

from urllib import response
from flask import json
from openai import OpenAI

class AISummarizer:

    def __init__(self):
        self.openaiclient = OpenAI(api_key="YOUR_OPENAI_API_KEY")        
        self.prompt = """
You are a movie domain expert. I will give you a JSON array where each item contains a `title` and an `overview` of a movie.

For each movie:
1. Use the title and overview, and also add details from your own movie knowledge if needed.
2. Write a rich and engaging summary in 60–120 words.
3. Do not repeat the same sentences from the overview. Rewrite in your own words.
4. Return the final output strictly as a JSON array of objects.
5. Each object must have exactly these keys: `title`, `summary`.

Example response format:
[
  {
    "title": "Movie Title",
    "summary": "Your rewritten and expanded summary here..."
  }
]

Now I will provide the input JSON. Produce only the final JSON array in your response, with no extra text.
"""    
    def summarize1(self, movies_recommendations_json):
        print("Movies Recommendations JSON in AISummarizer:", movies_recommendations_json)
        # The OpenAI Python client may expect `content` to be a list of
        # structured items where each item has a `type` and `text` field.
        # Send the prompt and user content in that shape to avoid the
        # "Missing required parameter: 'messages[1].content[0].type'" error.
        response = self.openaiclient.chat.completions.create(
            model="gpt-4",
            messages=[
                {
                    "role": "system",
                    "content": [
                        {"type": "text", "text": self.prompt}
                    ]
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": json.dumps(movies_recommendations_json)}
                    ]
                }
            ],
            temperature=0.7,
            max_tokens=1500,
        )

        print("AI Summarizer Response:", response)

        # Be resilient to different response shapes:
        # - Older clients may return a string at choices[0].message.content
        # - Newer clients may return a list of content items
        # Try attribute access first, then dict-style access, then fallbacks.
        content = None
        try:
            # object-like access
            content = response.choices[0].message.content
        except Exception:
            try:
                # dict-like access
                content = response["choices"][0]["message"]["content"]
            except Exception:
                content = None

        if isinstance(content, str):
            return content

        if isinstance(content, list):
            parts = []
            for item in content:
                if isinstance(item, dict):
                    parts.append(item.get("text", ""))
                else:
                    parts.append(getattr(item, "text", ""))
            return "".join(parts)

        # final fallback: return stringified content or full response
        if content is not None:
            return str(content)

        return str(response)



