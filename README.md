# Inn Good Hands AI Assistant

An isolated, WhatsApp-style conversational agent for **Inn Good Hands**, a pet
grooming studio and nail bar on Peddar Road, Mumbai. The studio grooms dogs and
cats, offers a Puppy Intro Groom, and runs a nail bar for people with Gel Polish,
Poly Gel Extensions, Russian Dry Manicure and Russian Dry Pedicure. The listed
address is A-3, Floor-Grd, Plot-23, A/D Wing, Poornima Apartment, Peddar Road,
Mumbai 400026.

Inn Good Hands publishes an official website at `https://inngoodhand.com/`. This
build uses the website's own service, contact, timing and booking-enquiry pages,
and keeps provenance for every claim.

This is a **prototype demonstration**. It is not connected to the brand's live
WhatsApp, booking, payment or appointment systems, and it cannot confirm prices,
appointment slots, groomer or nail-technician assignments, bookings or payments.

## What it does

- Holds a natural, conversation-first chat with real conversation history.
- Answers general pet-grooming and nail-care questions separately from verified
  business facts.
- Keeps replies short (normally 2-5 sentences, one follow-up question).
- Uses an in-memory conversation store only: no customer data is written to disk.
- Runs in deterministic mock mode until **Inn Good Hands-specific** Groq values
  are configured.
- Shows provenance for every business fact in `data/knowledge/`.

## Business facts

All business-specific claims come from `data/knowledge/business.json`, with
source URLs and access dates in `data/knowledge/sources.json` and
`data/knowledge/evidence_ledger.json`. The website and its privacy policy were
reviewed on 2026-12-14.

Key details:

- Address: A-3, Floor-Grd, Plot-23, A/D Wing, Poornima Apartment, Peddar Road,
  Mumbai 400026 (the site spells it "Peddar Road")
- Phone and WhatsApp: +91 9820633006 (`wa.me/919820633006`)
- Email: `enquiry@inngoodhand.com`
- Instagram: `https://www.instagram.com/inngoodhandsofficial/`
- Website: `https://inngoodhand.com/`
- Shop timings: Monday to Sunday, 11:00 AM to 8:00 PM, as a website listing that
  still needs confirmation for holidays and today's availability
- Pet services: full-body bath with premium products, breed-specific haircuts
  and styling, nail trimming and paw care, ear cleaning and teeth brushing, a
  sanitary trim and deodorising, plus a Puppy Intro Groom for first visits
- Nail bar: Gel Polish, Poly Gel Extensions, Russian Dry Manicure and Russian Dry
  Pedicure
- Suitable for: all breeds, anxious pets, puppies, kittens and senior pets, as
  described on the website
- Founder: Rashi, named on the website alongside two dog co-founders; no
  individual groomer or nail technician names or credentials are published
- CCTV: the website says grooming sessions can be watched live through CCTV
- Pickup and home visits: **not published**, so the assistant does not confirm
  either and asks the customer to check directly
- Prices: **no grooming or nail bar prices are published**, so every rate is
  quoted directly by Inn Good Hands
- Packages: no named packages are published; the services above are listed
  individually
- Payment and policy: no payment, deposit, cancellation, rescheduling or refund
  terms are published; only a privacy policy covering enquiry and appointment
  data
- Booking: phone, WhatsApp, email or the website's "Book A Session" enquiry form
  (name, 10-digit phone, email, service category, message); no live calendar or
  slot selection is published

The assistant must not invent any price, discount, offer, availability,
appointment confirmation, groomer detail, product brand or policy, and must tell
the customer that Inn Good Hands confirms final pricing and availability
directly.

## Safety rules

- No invented prices, discounts, offers, availability, inclusions, policies,
  contact details, booking statuses, groomer credentials or callbacks.
- A customer's own budget, date and locality are treated as enquiry context,
  never as a business price or confirmation.
- If no currency is stated, the assistant asks which currency instead of
  assuming one.
- No medical, skin, parasite, vaccination or nail-health advice; pet health
  questions are referred to a veterinarian and personal nail or skin concerns to
  a doctor or dermatologist.
- No false handoff: the assistant cannot forward an enquiry to a person.
- Provider errors are reported honestly; mock text is never substituted for a
  failed live AI response.
- Published shop timings are quoted only as a website listing, never as today's
  confirmed availability.

## Project layout

```
inn-good-hands-agent/
  main.py                       FastAPI app, health check, static hosting
  app/
    API/chat.py                 HTTP and WebSocket chat endpoints
    API/whatsapp.py             Disabled WhatsApp integration stub
    Core/config.py              Settings and environment handling
    Core/memory_store.py        Bounded in-memory conversation store
    Models/business.py          Provenance-labelled knowledge models
    Services/ai_provider.py     Mock and optional Groq providers, guardrails
    Services/conversation_engine.py  Intent, context and reply orchestration
    Services/knowledge.py       Knowledge loaders
  data/knowledge/               Business facts, sources and evidence ledger
  static/                       Chat interface
  Tests/                        Unit and integration tests
  render.yaml                   Render Blueprint (autoDeploy: false)
```

## Run locally

```powershell
cd inn-good-hands-agent
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8026
```

`.env` keeps `AI_PROVIDER_MODE=auto`, so the Groq key is used whenever it is
present. To force deterministic offline replies for a demo, set
`$env:AI_PROVIDER_MODE = "mock"` in that terminal before starting the app.

Open http://127.0.0.1:8026. Localhost is only for development; deployment
targets Render directly.

### Check whether the AI is actually connected

- The chat header shows **AI connected** when Groq is active, or
  **Mock demo mode - AI not connected** when it is not.
- `GET /health` reports `ai_provider_mode`, `provider_status` and
  `groq_configured`.
- If you see mock mode in a deployment, the server is missing `GROQ_API_KEY` or
  `GROQ_MODEL`. Add them in the Render dashboard and redeploy. The app never
  pretends mock replies are AI output.

## Run the tests

```powershell
python -m pytest -q
```

Tests never call a real AI provider and never spend API credits.

## Provider configuration

The default `AI_PROVIDER_MODE=auto` uses Groq only when **both** `GROQ_API_KEY`
and `GROQ_MODEL` are set; otherwise it stays in deterministic mock mode.

The demo Groq key is stored in the local gitignored `.env` (and in the Render
dashboard), never in the repository. For a real client, use a separate API key.

## Render deployment

See `DEPLOY_RENDER.md`. The blueprint sets `autoDeploy: false`, so no release
happens without an explicit human action.

## Limitations

- No live WhatsApp connection.
- No booking, payment or provider API access.
- No persistent customer storage.
- Website content can change at any time and is not a live quote.
