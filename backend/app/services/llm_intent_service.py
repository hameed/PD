import json
import httpx


class LLMIntentService:

    def detect(self, text: str) -> str:

        prompt = f"""
Du skal klassificere brugerens besked til præcis én intent.

Tilladte intents:
- member_balance
- start_payout
- faq
- request_status
- unknown

Regler:
- Spørgsmål om saldo, opsparing, penge eller pensionsbeløb => member_balance
- Ønske om udbetaling, starte pension eller få pension udbetalt => start_payout
- Generelle spørgsmål om pension, forsikring eller sundhed => faq
- Alt andet => unknown

Svar kun som JSON:
{{"intent": "..." }}

Brugerens besked:
{text}
"""

        response = httpx.post(
            "http://ollama:11434/api/generate",
            json={
                "model": "llama3.2:3b",
                "prompt": prompt,
                "stream": False
            },
            timeout=60
        )

        response.raise_for_status()

        raw = response.json()["response"]

        try:
            data = json.loads(raw)
            intent = data.get("intent", "unknown")
        except json.JSONDecodeError:
            return "unknown"

        allowed = {
            "member_balance",
            "start_payout",
            "faq",
            "request_status",
            "unknown",
        }

        if intent not in allowed:
            return "unknown"

        return intent