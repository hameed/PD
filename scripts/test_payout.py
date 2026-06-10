import json
import urllib.request


BASE_URL = "http://localhost:8000"


def post(
    url: str,
    payload: dict
):

    request = urllib.request.Request(
        f"{BASE_URL}{url}",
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


def post_no_body(
    url: str
):

    request = urllib.request.Request(
        f"{BASE_URL}{url}",
        method="POST"
    )

    with urllib.request.urlopen(
        request,
        timeout=30
    ) as response:

        return json.loads(
            response.read().decode()
        )


def print_step(
    title: str,
    request_data,
    response_data
):

    print()
    print("=" * 80)
    print(title)
    print("=" * 80)

    print()
    print("REQUEST")
    print("-" * 80)

    print(
        json.dumps(
            request_data,
            indent=2,
            ensure_ascii=False
        )
    )

    print()
    print("RESPONSE")
    print("-" * 80)

    print(
        json.dumps(
            response_data,
            indent=2,
            ensure_ascii=False
        )
    )


def main():

    user_id = "123"

    request_data = {
        "user_id": user_id,
        "message":
            "Jeg vil have min pension udbetalt"
    }

    result = post(
        "/chat",
        request_data
    )

    print_step(
        "1. Start payout",
        request_data,
        result
    )

    request_data = {
        "user_id": user_id,
        "message": "ja"
    }

    result = post(
        "/chat",
        request_data
    )

    print_step(
        "2. Confirm payout",
        request_data,
        result
    )

    request_id = result["request_id"]

    request_data = {
        "user_id": user_id,
        "message":
            "Hvad er status på min udbetaling?"
    }

    result = post(
        "/chat",
        request_data
    )

    print_step(
        "3. Status before approval",
        request_data,
        result
    )

    request_data = {
        "request_id": request_id
    }

    result = post_no_body(
        f"/mitid/approve/{request_id}"
    )

    print_step(
        "4. MitID approval",
        request_data,
        result
    )

    request_data = {
        "user_id": user_id,
        "message":
            "Hvad er status på min udbetaling?"
    }

    result = post(
        "/chat",
        request_data
    )

    print_step(
        "5. Status after approval",
        request_data,
        result
    )


if __name__ == "__main__":
    main()