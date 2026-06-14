Jeg ville erstatte hele sektionen med følgende, fordi den afspejler de seneste erkendelser om authentication, authorization og adskillelsen mellem read- og write-flows:

Arkitektur

PoC’en adskiller tre typer forespørgsler:

Type	Eksempel	Krav
FAQ / generel viden	“Hvilke forsikringer tilbyder PensionDanmark?”	Open access
Medlemsdata	“Hvor stor er min opsparing?”	Authentication + authorization
Kritisk handling	“Jeg vil have min pension udbetalt”	Authentication + authorization + MitID

Komponentdiagram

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
        │                   │
        v                   v
  Read Flow            Write Flow
        │                   │
        │                   v
        │         ┌─────────────────────┐
        │         │ PayoutRequestService│
        │         └──────────┬──────────┘
        │                    │
        │                    v
        │         ┌─────────────────────┐
        │         │     MitID Stub      │
        │         └──────────┬──────────┘
        │                    │
        │                    v
        │         ┌─────────────────────┐
        │         │ RequestProcessor    │
        │         └──────────┬──────────┘
        │                    │
        │                    v
        │         ┌─────────────────────┐
        │         │   PayoutService     │
        │         └─────────────────────┘
        │
        │
        ├───────────────┐
        │               │
        v               v
┌──────────────┐   ┌─────────────────────┐
│ MemberService│   │ FAQ / RAG Services  │
└──────────────┘   └─────────────────────┘

Brugerinteraktioner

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

Dataflows

FAQ

Bruger
  ↓
Conversation API
  ↓
Intent Routing
  ↓
FAQ / RAG
  ↓
Svar

Ingen medlemsdata behandles.

Medlemsdata

Bruger
  ↓
Authentication
  ↓
Conversation API
  ↓
Intent Routing
  ↓
Authorization
  ↓
MemberService
  ↓
Svar

I denne PoC sendes user_id i requesten.

I en produktionsløsning bør brugeridentiteten komme fra den autentificerede session og ikke fra klientens payload.

Kritisk handling

Bruger
  ↓
Conversation API
  ↓
Intent Routing
  ↓
Bekræftelse
  ↓
PayoutRequestService
  ↓
MitID
  ↓
RequestProcessor
  ↓
PayoutService
  ↓
Status / reference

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

Separation of Concerns

Chatbotten fortolker brugerens hensigt.

Forretningslogikken ligger i dedikerede services.

Read vs Write Separation

Read-operationer kan returnere information.

Write-operationer må ikke udføres direkte af chatbotten.

Authentication vs Authorization

Autentifikation identificerer medlemmet.

Autorisation afgør hvilke data og handlinger medlemmet har adgang til.

Controlled Execution

Kritiske handlinger udføres aldrig direkte af den konversationelle komponent.

Alle handlinger går gennem et request-flow med efterfølgende autorisation og behandling.

Arkitekturprincip

Chatbotten forstår brugerens hensigt.
Sikkerhedsmodellen afgør,
hvad chatbotten må gøre.
Forretningsservices udfører handlingen.

FAQ
↓
Open Access
Member Data
↓
Authentication + Authorization
Write Action
↓
Authentication + Authorization + MitID
