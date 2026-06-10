from fastapi import APIRouter

from app.models.chat import ChatRequest
from app.models.chat import ChatResponse

from app.services.intent_service import IntentService
from app.services.member_service import MemberService
from app.services.session_service import SessionService
from app.services.payout_service import PayoutService
from app.services.faq_service import FAQService
from app.services.llm_intent_service import LLMIntentService
from app.services.rag_service import RagService

router = APIRouter()

intent_service = IntentService()
member_service = MemberService()
session_service = SessionService()
payout_service = PayoutService()
faq_service = FAQService()
llm_intent_service = LLMIntentService()
rag_service = RagService()

def process_request(
    request: ChatRequest,
    intent: str
) -> ChatResponse:

    pending_action = (
        session_service.get_pending_action(
            request.user_id
        )
    )

    message = request.message.lower()

    if pending_action == "start_payout":

        if message in ["ja", "yes"]:

            result = (
                payout_service.start_payout(
                    request.user_id
                )
            )

            session_service.clear_pending_action(
                request.user_id
            )

            return ChatResponse(
                intent="start_payout_confirmed",
                answer=(
                    "Udbetalingen er "
                    f"igangsat. Reference: "
                    f"{result['reference']}"
                )
            )

        if message in ["nej", "no"]:

            session_service.clear_pending_action(
                request.user_id
            )

            return ChatResponse(
                intent="cancelled",
                answer="Handling annulleret."
            )

    if intent == "member_balance":

        member = (
            member_service
            .get_member_balance(
                request.user_id
            )
        )

        return ChatResponse(
            intent=intent,
            answer=(
                f"Din opsparing er "
                f"{member['balance']} kr."
            )
        )

    if intent == "start_payout":

        session_service.set_pending_action(
            request.user_id,
            "start_payout"
        )

        return ChatResponse(
            intent=intent,
            answer=(
                "Vil du bekræfte "
                "at du ønsker "
                "at starte en "
                "udbetaling? "
                "(ja/nej)"
            )
        )

    if intent == "faq":

        answer = faq_service.search(
            request.message
        )

        return ChatResponse(
            intent="faq",
            answer=(
                answer
                or "Jeg fandt ikke et relevant svar i FAQ'en."
            )
        )

    return ChatResponse(
        intent="unknown",
        answer=(
            "Jeg forstod ikke "
            "forespørgslen."
        )
    )


@router.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):

    intent = intent_service.detect(
        request.message
    )

    return process_request(
        request,
        intent
    )

@router.post(
    "/chat/llm",
    response_model=ChatResponse
)
def chat_llm(request: ChatRequest):

    intent = llm_intent_service.detect(
        request.message
    )

    return process_request(
        request,
        intent
    )

@router.post(
    "/chat/rag",
    response_model=ChatResponse
)
def chat_rag(request: ChatRequest):

    intent = llm_intent_service.detect(
        request.message
    )

    if intent == "faq" or intent == "unknown":

        answer = rag_service.search(
            request.message
        )

        if (
            answer
            != "Jeg fandt ikke et relevant svar i vidensgrundlaget."
        ):
            return ChatResponse(
                intent="faq",
                answer=answer
            )

    return process_request(
        request,
        intent
    )