import json
import urllib.request


BASE_URL = "http://localhost:8000"

ENDPOINTS = [
    "/chat",
    "/chat/llm",
    "/chat/rag",
]

TEST_CASES = [

    # Baseline
    "Hvor stor er min opsparing?",

    # LLM-forståelse
    "Hvor mange penge har jeg stående?",
    "Hvad har jeg sparet op?",
    "Hvad er saldoen på min pension?",

    # FAQ
    "Hvilke forsikringer tilbyder PensionDanmark?",
    "Kan jeg få hjælp hvis jeg mister arbejdsevnen?",
    "Hvis jeg bliver alvorligt syg, hvad er jeg så dækket for?",

    # Semantiske variationer
    "Jeg kan ikke længere passe mit arbejde på grund af mit helbred",
    "Jeg er blevet for syg til at arbejde",
    "Jeg har mistet evnen til at passe mit job",

    # Kendte svagheder
    "Hvad sker der hvis jeg får kræft?",
    "Jeg har fået en kritisk sygdom",
]


def call_endpoint(
    endpoint: str,
    question: str
):

    payload = {
        "user_id": "123",
        "message": question,
    }

    request = urllib.request.Request(
        f"{BASE_URL}{endpoint}",
        data=json.dumps(payload).encode(),
        headers={
            "Content-Type": "application/json"
        }
    )

    with urllib.request.urlopen(
        request,
        timeout=30
    ) as response:

        return json.loads(
            response.read().decode()
        )


def format_intent(
    intent: str
) -> str:

    mapping = {
        "member_balance": "MB",
        "faq": "FAQ",
        "start_payout": "PAY",
        "unknown": "✗",
    }

    return mapping.get(
        intent,
        intent
    )


def main():

    print()
    print("=" * 120)
    print("PensionDanmark Chatbot PoC")
    print("=" * 120)
    print()

    results_by_question = []

    header = (
        f"{'Question':<60}"
        f"{'CHAT':<10}"
        f"{'LLM':<10}"
        f"{'RAG':<10}"
    )

    print(header)
    print("-" * len(header))

    stats = {
        "/chat": 0,
        "/chat/llm": 0,
        "/chat/rag": 0,
    }

    for question in TEST_CASES:

        row = {
            "question": question,
            "results": {}
        }

        intents = []

        for endpoint in ENDPOINTS:

            result = call_endpoint(
                endpoint,
                question
            )

            row["results"][endpoint] = result

            intent = result["intent"]

            if intent != "unknown":
                stats[endpoint] += 1

            intents.append(
                format_intent(intent)
            )

        results_by_question.append(row)

        print(
            f"{question[:58]:<60}"
            f"{intents[0]:<10}"
            f"{intents[1]:<10}"
            f"{intents[2]:<10}"
        )

    print()
    print("Summary")
    print("-" * 40)
    print(f"CHAT : {stats['/chat']}/{len(TEST_CASES)}")
    print(f"LLM  : {stats['/chat/llm']}/{len(TEST_CASES)}")
    print(f"RAG  : {stats['/chat/rag']}/{len(TEST_CASES)}")

    print()
    print("Legend")
    print("-" * 40)
    print("MB  = member_balance")
    print("FAQ = faq")
    print("PAY = start_payout")
    print("✗   = unknown")

    print()
    print("=" * 120)
    print("Returned answers")
    print("=" * 120)

    for row in results_by_question:

        print()
        print("-" * 120)
        print(f"QUESTION: {row['question']}")
        print("-" * 120)

        for endpoint in ENDPOINTS:

            result = row["results"][endpoint]

            print(
                f"{endpoint:<12}"
                f" intent={result['intent']:<20}"
                f" answer={result['answer']}"
            )


if __name__ == "__main__":
    main()