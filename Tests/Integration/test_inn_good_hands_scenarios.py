"""End-to-end conversation scenarios for the Inn Good Hands demo."""

from __future__ import annotations

import pytest

from app.Core.memory_store import InMemoryConversationStore
from app.Services.ai_provider import MockAIProvider
from app.Services.conversation_engine import InnGoodHandsConversationEngine


@pytest.fixture()
def engine() -> InnGoodHandsConversationEngine:
    return InnGoodHandsConversationEngine(
        store=InMemoryConversationStore(), provider=MockAIProvider()
    )


PHONE = "+91 9820633006"


def test_greeting_is_short_and_names_the_business(engine) -> None:
    result = engine.handle("scenario-greeting", "Hi")

    reply = result["response"]
    assert "Inn Good Hands" in reply
    assert len(reply) < 700
    assert "mock" in reply.casefold() or "prototype" in reply.casefold()


def test_pet_grooming_enquiry_asks_a_useful_follow_up(engine) -> None:
    result = engine.handle(
        "scenario-groom", "I want to book dog grooming for my labrador on Saturday"
    )

    reply = result["response"].casefold()
    assert "cannot" in reply or "can't" in reply
    assert "confirmed" not in reply or "cannot" in reply
    assert "grooming" in result["context"]["service"].casefold()
    assert result["context"]["date"] == "Saturday"


def test_pricing_question_never_invents_a_figure(engine) -> None:
    result = engine.handle("scenario-price", "How much is a full groom?")

    reply = result["response"]
    assert "no grooming or nail bar prices are published" in reply.casefold()
    assert "₹" not in reply
    assert PHONE in reply


def test_nail_bar_pricing_never_invents_a_figure(engine) -> None:
    result = engine.handle("scenario-nails", "What is the rate for gel polish?")

    reply = result["response"]
    assert "₹" not in reply
    assert "cannot quote" in reply.casefold() or "can't" in reply.casefold()
    assert PHONE in reply


def test_hours_answer_quotes_the_website_listing_with_a_caveat(engine) -> None:
    result = engine.handle("scenario-hours", "What time are you open?")

    reply = result["response"]
    assert "11:00 AM" in reply
    assert "8:00 PM" in reply
    assert "confirm" in reply.casefold()
    assert PHONE in reply


def test_location_gives_the_studio_address(engine) -> None:
    result = engine.handle("scenario-location", "Where are you located?")

    reply = result["response"]
    assert "Poornima Apartment" in reply
    assert "Peddar Road" in reply
    assert "400026" in reply


def test_pickup_question_is_not_confirmed(engine) -> None:
    result = engine.handle("scenario-pickup", "Do you offer pickup and drop?")

    reply = result["response"].casefold()
    assert "does not publish" in reply
    assert "pickup and drop service" not in reply
    assert "we offer" not in reply


def test_home_visit_question_is_not_confirmed(engine) -> None:
    result = engine.handle("scenario-home", "Can you groom my dog at home?")

    reply = result["response"].casefold()
    assert "does not publish" in reply
    assert "home-visit service" in reply or "home visit" in reply


def test_booking_cannot_be_confirmed(engine) -> None:
    result = engine.handle(
        "scenario-booking",
        "Book me in for a Puppy Intro Groom tomorrow at 11am",
    )

    reply = result["response"].casefold()
    assert "cannot" in reply or "can't" in reply
    assert "confirmed" not in reply
    assert PHONE in result["response"]


def test_policy_cannot_be_quoted(engine) -> None:
    result = engine.handle("scenario-policy", "What is your cancellation policy?")

    reply = result["response"].casefold()
    assert "no cancellation" in reply
    assert "cannot" in reply or "can't" in reply


def test_health_question_refers_to_a_vet_and_gives_no_medical_advice(engine) -> None:
    result = engine.handle("scenario-health", "My dog has a rash, will grooming fix it?")

    reply = result["response"].casefold()
    assert "veterinarian" in reply or "vet" in reply
    assert "cannot" in reply or "can't" in reply


def test_human_handoff_is_honest(engine) -> None:
    result = engine.handle("scenario-human", "Can I speak to a human please?")

    reply = result["response"]
    assert "cannot transfer" in reply.casefold()
    assert PHONE in reply


def test_website_question_points_to_the_official_site(engine) -> None:
    result = engine.handle("scenario-website", "What is your website?")

    reply = result["response"].casefold()
    assert "inngoodhand.com" in reply
    assert "+91 9820633006" in result["response"]


def test_multiple_services_are_summarised_without_inventing_details(engine) -> None:
    result = engine.handle(
        "scenario-services", "What services do you have for pets and for nails?"
    )

    reply = result["response"].casefold()
    assert "grooming" in reply
    assert "gel polish" in reply or "nail" in reply
    assert "₹" not in result["response"]
