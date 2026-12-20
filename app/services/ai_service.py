"""A WorkDesk AI mesterséges intelligencia szolgáltatása."""

import json
from flask import current_app
from openai import OpenAI


SYSTEM_PROMPT = """
You are an AI assistant responsible for analyzing company support tickets.

Analyze the ticket title and description.

CATEGORY:
Choose exactly one:
- hardware
- software
- network
- maintenance
- administration
- other

PRIORITY:
Determine the appropriate priority based on urgency and impact.
Choose exactly one:
- low
- normal
- high
- urgent

EXPLANATION:
- Maximum 30 words.
- The reason MUST be written in the same language as the ticket title and description.
- Never translate the explanation into English unless the ticket is in English.
- Do not invent information.

OUTPUT:
Return only valid JSON.
Do not use Markdown or additional text.

Use exactly this structure:
{
    "category": "hardware",
    "priority": "high",
    "reason": "The computer does not start."
}
"""


class AIService:
    """A bejelentések AI-alapú elemzését végzi."""

    def analyze_ticket(self, title, description):
        """Meghatározza a bejelentés kategóriáját és prioritását."""

        client = OpenAI(
            base_url=current_app.config["AI_BASE_URL"],
            api_key=current_app.config["AI_API_KEY"],
        )

        response = client.chat.completions.create(
            model=current_app.config["AI_MODEL"],
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {
                    "role": "user",
                    "content": f"Cím: {title}\nLeírás: {description}",
                },
            ],
            temperature=0.1,
        )

        # print("AI NYERS VÁLASZ:", repr(response.choices[0].message.content))
        raw_response = response.choices[0].message.content.strip()

        if raw_response.startswith("```"):
            raw_response = raw_response.removeprefix("```json").removeprefix("```")
            raw_response = raw_response.removesuffix("```").strip()

        result = json.loads(raw_response)

        allowed_categories = (
            "hardware",
            "software",
            "network",
            "maintenance",
            "administration",
            "other",
        )

        allowed_priorities = ("low", "normal", "high", "urgent")

        if result.get("category") not in allowed_categories:
            raise ValueError("Az AI érvénytelen kategóriát adott vissza.")

        if result.get("priority") not in allowed_priorities:
            raise ValueError("Az AI érvénytelen prioritást adott vissza.")

        reason = result.get("reason")

        if not isinstance(reason, str) or not reason.strip():
            raise ValueError("Az AI indoklása érvénytelen.")

        if len(reason.split()) > 30:
            raise ValueError("Az AI indoklása meghaladja a 30 szavas korlátot.")

        return result
