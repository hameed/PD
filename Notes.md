Her er en opdateret README-sektion, du kan indsætte/erstatte arkitekturdelen med:

## Arkitektur
PoC'en adskiller tre typer forespørgsler:
| Type | Eksempel | Krav |
|---|---|---|
| FAQ / generel viden | "Hvilke forsikringer tilbyder PensionDanmark?" | Open access |
| Medlemsdata | "Hvor stor er min opsparing?" | Authentication + authorization |
| Kritisk handling | "Jeg vil have min pension udbetalt" | Authentication + authorization + MitID |
## Komponentdiagram
```text
┌─────────────────────────────────────────┐
│                 Bruger                  │
└───────────────────┬─────────────────────┘
                    │
                    v
┌─────────────────────────────────────────┐
│           Conversation API              │
│        /chat /chat/llm /chat/rag        │
└───────────────────┬─────────────────────┘
                    │
                    v
┌─────────────────────────────────────────┐
│             Intent Routing              │
└───────┬───────────────────┬─────────────┘
        │                   │
        v                   v
  Read Flow            Write Flow
        │                   │
        v                   v
┌──────────────┐   ┌─────────────────────┐
│ MemberService│   │ PayoutRequestService│
└──────────────┘   └──────────┬──────────┘
                              │
┌─────────────────────┐       v
│ FAQ / RAG Services  │   ┌─────────────────────┐
└─────────────────────┘   │     MitID Stub      │
                          └──────────┬──────────┘
                                     │
                                     v
                          ┌─────────────────────┐
                          │ RequestProcessor    │
                          └──────────┬──────────┘
                                     │
                                     v
                          ┌─────────────────────┐
                          │   PayoutService     │
                          └─────────────────────┘

Sikkerhedsmodel

                    Bruger
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        v              v              v
      FAQ        Medlemsdata     Handling
        │              │              │
        v              v              v
   Open Access    Login kræves   Login kræves
                       │              │
                       │              v
                       │         MitID kræves
                       │
                       v
                    Svar

Udbetalingsflow

Bruger
  |
  | "Jeg vil have min pension udbetalt"
  v
Conversation API
  |
  | Intent: start_payout
  v
Bruger
  |
  | "ja"
  v
Conversation API
  |
  v
PayoutRequestService
  |
  | Opretter REQ-1
  v
MitID Stub
  |
  | Godkender REQ-1
  v
RequestProcessor
  |
  | Finder godkendt request
  v
PayoutService
  |
  | Udfører udbetaling
  v
Status = completed
Reference = PAYOUT-12345

Designprincipper

Chatbotten fungerer som et sprogligt interface, ikke som et autoritativt forretningssystem.

Read-operationer kan returnere information direkte, når adgangskravene er opfyldt.

Write-operationer må ikke udføres direkte af chatbotten. De skal oprettes som anmodninger, autoriseres og behandles gennem et separat flow.

Kort sagt:

Chatbotten bestemmer, hvad brugeren ønsker.
Sikkerhedsmodellen bestemmer, hvad chatbotten må gøre ved det.