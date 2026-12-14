from __future__ import annotations

from app.Services.knowledge import load_evidence_ledger, load_knowledge, load_sources


def test_profile_loads_verified_business_identity() -> None:
    profile = load_knowledge()

    assert profile.name == "Inn Good Hands"
    assert profile.website == "https://inngoodhand.com/"
    assert "official website" in profile.website_status.casefold()

    location = profile.fact("location")
    assert location is not None
    assert "Peddar Road" in location.value
    assert "400026" in location.value
    assert location.safe_to_state is True


def test_every_fact_has_provenance_and_a_source_date() -> None:
    profile = load_knowledge()

    assert profile.facts
    for fact in profile.facts:
        assert fact.key, "fact key missing"
        assert fact.value, fact.key
        assert fact.confidence, fact.key
        assert fact.source_url and fact.source_url.startswith("https://"), fact.key
        assert fact.source_date == "2026-12-14", fact.key
        assert isinstance(fact.safe_to_state, bool)


def test_contact_facts_are_safe_to_state() -> None:
    profile = load_knowledge()

    for key in (
        "phone",
        "whatsapp",
        "email",
        "instagram",
        "location",
        "hours",
        "services",
        "nail_bar",
        "booking",
        "pricing",
    ):
        fact = profile.fact(key)
        assert fact is not None, key
        assert fact.safe_to_state is True, key

    phone = profile.fact("phone")
    assert phone is not None
    assert "+91 9820633006" in phone.value

    whatsapp = profile.fact("whatsapp")
    assert whatsapp is not None
    assert "919820633006" in whatsapp.value

    email = profile.fact("email")
    assert email is not None
    assert "enquiry@inngoodhand.com" in email.value

    instagram = profile.fact("instagram")
    assert instagram is not None
    assert "instagram.com/inngoodhandsofficial" in instagram.value


def test_published_hours_are_recorded_as_a_website_listing() -> None:
    profile = load_knowledge()

    hours = profile.fact("hours")
    assert hours is not None
    assert "Monday to Sunday" in hours.value
    assert "11:00 AM" in hours.value
    assert "8:00 PM" in hours.value
    assert "confirm" in hours.caveat.casefold()


def test_services_cover_pet_grooming_and_the_nail_bar() -> None:
    profile = load_knowledge()

    services = profile.fact("services")
    nail_bar = profile.fact("nail_bar")
    assert services is not None
    assert nail_bar is not None

    pet_text = services.value.casefold()
    for term in ("dog", "cat", "bath", "haircut", "nail", "ear", "teeth", "puppy"):
        assert term in pet_text, term

    nail_text = nail_bar.value.casefold()
    for term in ("gel polish", "poly gel", "russian dry manicure", "russian dry pedicure"):
        assert term in nail_text, term


def test_no_named_packages_are_published() -> None:
    profile = load_knowledge()

    assert profile.packages == ()
    assert profile.promotions == ()


def test_pricing_fact_says_no_price_is_published() -> None:
    profile = load_knowledge()

    pricing = profile.fact("pricing")
    assert pricing is not None
    assert "no grooming, nail bar or treatment prices are published" in (
        pricing.value.casefold()
    )
    assert pricing.safe_to_state is True


def test_booking_fact_describes_an_enquiry_form_not_a_calendar() -> None:
    profile = load_knowledge()

    booking = profile.fact("booking")
    assert booking is not None
    lowered = booking.value.casefold()
    assert "book a session" in lowered
    assert "no live booking calendar" in lowered
    assert "cannot submit the form" in booking.caveat.casefold()


def test_unknown_topics_cover_live_and_sensitive_claims() -> None:
    profile = load_knowledge()
    joined = " ".join(profile.unknown_topics).casefold()

    for term in (
        "price",
        "availability",
        "refund",
        "payment",
        "policy",
        "promotion",
        "handoff",
        "pickup",
        "home visit",
        "medical",
    ):
        assert term in joined, term


def test_sources_are_public_and_dated() -> None:
    sources = load_sources()

    assert len(sources) >= 3
    assert all(source["source"].startswith("https://") for source in sources)
    assert all(source["fetched"] == "2026-12-14" for source in sources)


def test_evidence_ledger_has_public_sources_and_conservative_flags() -> None:
    ledger = load_evidence_ledger()

    assert ledger
    allowed = {"verified", "third_party_editorial", "third_party_directory"}
    for entry in ledger:
        assert entry["source"].startswith("https://")
        assert entry["status"] in allowed
        assert isinstance(entry["safe_to_state"], bool)
