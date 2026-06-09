Det giver god mening. Hvis du sender den til PensionDanmark, er det faktisk naturligt at have dansk først og engelsk bagefter.

Jeg ville skrive den danske del sådan:

# PensionDanmark Chatbot PoC
Et lille proof-of-concept for en medlemsvendt chatbot.
Formålet er at demonstrere en arkitektur, hvor generel viden, personlige medlemsoplysninger og kritiske handlinger håndteres adskilt for at sikre sikkerhed, gennemsigtighed og kontrol.
PoC'en demonstrerer tre centrale scenarier:
1. Besvarelse af generelle spørgsmål baseret på vidensmateriale
2. Besvarelse af personlige spørgsmål baseret på medlemsdata
3. Udførelse af handlinger på vegne af medlemmet efter eksplicit bekræftelse
## Arkitektur
```text
Bruger
  |
  v
Conversation API
  |
  +--> FAQ / Videnslag
  |
  +--> Intent Router
            |
            +--> MemberService
            |
            +--> Pending Action
                      |
                      v
                Bekræftelse
                      |
                      v
                PayoutService

Designprincip

Chatbotten hjælper med at forstå brugerens hensigt, men forretningslogikken ligger i dedikerede services.

Kritiske handlinger udføres aldrig direkte af chatbotten og kræver eksplicit bekræftelse fra brugeren.

Start systemet

docker-compose up -d --build

Test: Personlige oplysninger

curl -X POST \
  "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
        "user_id": "123",
        "message": "Hvor stor er min opsparing?"
      }'

Test: Kritisk handling

curl -X POST \
  "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
        "user_id": "123",
        "message": "Jeg vil gerne have min pension udbetalt"
      }'

Bekræft handlingen:

curl -X POST \
  "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
        "user_id": "123",
        "message": "ja"
      }'

Test: Generelle spørgsmål

curl -X POST \
  "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
        "user_id": "123",
        "message": "Hvilke forsikringer tilbyder PensionDanmark?"
      }'

Formål

Denne PoC demonstrerer, hvordan en chatbot til pensions- og forsikringsområdet kan kombinere naturlig dialog med kontrolleret adgang til medlemsdata og forretningskritiske handlinger.

------------------------------------------------

English version

Her er en kort README.md, der passer til projektet:

# PensionDanmark Chatbot PoC
A small proof-of-concept for a member-facing AI chatbot architecture.
The goal is to demonstrate a safe separation between:
1. General knowledge
2. Personal member data
3. Critical member actions
The PoC intentionally avoids letting the conversational layer execute critical business actions directly.
## Architecture
```text
User
  |
  v
Conversation API
  |
  +--> FAQ / Knowledge Layer
  |
  +--> Intent Router
            |
            +--> MemberService
            |
            +--> Pending Action
                      |
                      v
                Confirmation
                      |
                      v
                PayoutService

Design Principle

The chatbot may help interpret user intent, but business logic remains in dedicated services.

Critical actions require explicit confirmation before execution.

Run

docker-compose up -d --build

Test: Personal Data

curl -X POST \
  "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
        "user_id": "123",
        "message": "Hvor stor er min opsparing?"
      }'

Test: Critical Action

curl -X POST \
  "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
        "user_id": "123",
        "message": "Jeg vil gerne have min pension udbetalt"
      }'

Then confirm:

curl -X POST \
  "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
        "user_id": "123",
        "message": "ja"
      }'

Test: General FAQ

curl -X POST \
  "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
        "user_id": "123",
        "message": "Hvilke forsikringer tilbyder PensionDanmark?"
      }'

Purpose

This PoC demonstrates how a chatbot for pension and insurance services can combine conversational interaction with controlled access to sensitive data and business-critical actions.

