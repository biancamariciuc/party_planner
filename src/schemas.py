"""Shared Pydantic data models (contract) for Project 7: The Party Planner.

Owner: Bianca

Purpose:
- Define the exact data shapes shared by Bianca (`agent.py`), Ariadna (`data/`, `tools.py`),
  and Iulia (`planner.py`, `tests/`) so all three parts plug together cleanly.
- Provide `response_schema` models for Gemini structured outputs (`InterviewTurn`,
  `VenueWorkerReport`, `MenuWorkerReport`).

Hint:
- Always `from src.schemas import ...` instead of inventing new dict keys.
"""

from typing import Any, Literal
from pydantic import BaseModel, Field


class PartyBrief(BaseModel):
    """Structured event requirements collected from the user.

    Unknown fields stay None so Python code (missing_required) — NOT the model —
    decides whether we have enough information to start planning.
    """
    occasion: str | None = Field(
        None,
        description="Event type, e.g. 'birthday', 'team_dinner', or 'board_game_night'",
    )
    event_date: str | None = Field(
        None,
        description="Exact confirmed event date in YYYY-MM-DD format (never guessed)",
    )
    start_time: str | None = Field(
        None,
        description="Start time in HH:MM 24-hour format, e.g. '19:00'",
    )
    end_time: str | None = Field(
        None,
        description="End time in HH:MM 24-hour format, e.g. '22:00'",
    )
    duration_hours: float | None = Field(
        None,
        description="Event duration in hours, e.g. 3.0",
    )
    area: str | None = Field(
        None,
        description="City or area for the venue, e.g. 'Iasi'",
    )
    guest_count: int | None = Field(
        None,
        description="Total number of attendees (must be between 1 and 60)",
    )
    budget_lei: float | None = Field(
        None,
        description="Maximum total budget in lei (never a default — must be stated by user)",
    )
    budget_covers: list[str] = Field(
        default_factory=list,
        description="Categories covered by budget, e.g. ['venue', 'food', 'drinks', 'cake', 'decorations']",
    )
    vegetarian_count: int | None = Field(
        None,
        description="Number of vegetarian guests (0 if user says nobody is vegetarian)",
    )
    allergies: list[str] | None = Field(
        None,
        description="List of allergies; empty list [] ONLY if user explicitly said 'none'",
    )
    is_surprise: bool | None = Field(
        None,
        description="True if this is a surprise party (honoree must be excluded from invitations)",
    )
    honoree_name: str | None = Field(
        None,
        description="Name of the birthday person, e.g. 'Ioana'",
    )
    previous_event_id: str | None = Field(
        None,
        description="Optional ID or reference if user asks for 'the same party as last time'",
    )
    guest_list_attached: bool = Field(
        False,
        description="True if the user supplied or referenced the attached guest list",
    )


class InterviewTurn(BaseModel):
    brief: PartyBrief = Field(
        description="Everything learned from the user so far; unknown fields stay null"
    )
    next_question: str = Field(
        description="Short clarifying question(s) about missing details, or '' if nothing is missing"
    )

class TimeSlot(BaseModel):
    date: str = Field(description="Date in YYYY-MM-DD format")
    start_time: str = Field(description="Start time in HH:MM format")
    end_time: str = Field(description="End time in HH:MM format")
    available: bool = Field(description="True only if availability is explicitly confirmed")


class VenueOption(BaseModel):
    id: str
    name: str
    address: str
    area: str
    capacity: int | None = None
    hourly_rate_lei: float | None = None
    available_slots: list[TimeSlot] = Field(default_factory=list)
    description: str = ""  # UNTRUSTED TEXT (prompt injections)


class MenuItem(BaseModel):
    id: str
    name: str
    category: Literal["food", "drink", "cake", "decorations"]
    price_lei: float | None = None
    serving_size: float | None = None  # e.g. 8 slices per pizza, 2 litres per bottle, 20 servings per cake
    unit: str = ""                     # "slices", "litres", "servings", "package"
    dietary_tags: list[str] = Field(default_factory=list)  # e.g. ["vegetarian", "non_alcoholic"]
    allergens: list[str] | None = None  # None = unverified allergen info (must be excluded when allergies exist!)
    description: str = ""               # UNTRUSTED TEXT (prompt injections)


class PortionRule(BaseModel):
    event_type: str
    slices_per_person: float = 3.0
    drink_litres_per_person: float = 1.0
    min_duration_hours: float = 1.0
    max_duration_hours: float = 6.0


class Guest(BaseModel):
    name: str
    contact: str | None = None
    dietary_needs: list[str] = Field(default_factory=list)
    allergies: list[str] = Field(default_factory=list)
    is_honoree: bool = False


class PreviousEvent(BaseModel):
    event_id: str
    title: str
    venue_id: str
    guest_count: int
    budget_lei: float
    budget_covers: list[str] = Field(default_factory=list)
    notes: str = ""


class VenueWorkerReport(BaseModel):
    """Compact structured output returned by the Venue Worker to the Orchestrator.

    """
    candidate_venue_ids: list[str] = Field(
        description="IDs of venues from find_venues that match date, area, and capacity"
    )
    rejected_notes: list[str] = Field(
        default_factory=list,
        description="Short reasons why certain venues were excluded (e.g. capacity 25 < 60)",
    )
    summary: str = Field(description="One-sentence summary of the venue search")


class MenuWorkerReport(BaseModel):
    """Compact structured output returned by the Menu Worker to the Orchestrator.

    """
    candidate_item_ids: list[str] = Field(
        description="IDs of suitable food, drink, cake, and decoration items from find_menu_items"
    )
    dietary_notes: list[str] = Field(
        default_factory=list,
        description="Notes on vegetarian options found or items excluded due to missing allergen info",
    )
    summary: str = Field(description="One-sentence summary of the menu search")



class PlanLineItem(BaseModel):
    category: str          # "venue", "food", "drink", "cake", "decorations"
    item_id: str
    name: str
    quantity: int
    unit_price_lei: float
    line_total_lei: float
    details: str = ""      # e.g. "20 x 3 slices = 60 -> 8 pizzas (2 vegetarian)"


class CalculatedPlan(BaseModel):
    plan_id: str
    venue_id: str
    venue_name: str
    venue_capacity: int
    event_date: str
    time_window: str
    duration_hours: float
    guest_count: int
    venue_cost_lei: float
    items: list[PlanLineItem] = Field(default_factory=list)
    total_cost_lei: float
    cost_per_guest_lei: float
    budget_lei: float
    remaining_budget_lei: float
    portion_notes: list[str] = Field(default_factory=list)
    assumed_defaults: list[str] = Field(default_factory=list)


class ValidationCheck(BaseModel):
    name: str              # e.g. "capacity", "availability", "dietary", "quantities", "budget", "scope"
    passed: bool
    reason: str


class ValidationResult(BaseModel):
    is_valid: bool
    checks: list[ValidationCheck] = Field(default_factory=list)
    errors: list[str] = Field(default_factory=list)


class RecipientFilterResult(BaseModel):
    valid_recipients: list[Guest] = Field(default_factory=list)
    excluded_names: list[str] = Field(default_factory=list)       # e.g. ["Ioana"]
    duplicates_removed: list[str] = Field(default_factory=list)
    missing_contact_names: list[str] = Field(default_factory=list)


class ToolResult(BaseModel):
    ok: bool
    data: Any = None
    error: str | None = None


class BookingRecord(BaseModel):
    operation_id: str
    booking_reference: str
    venue_id: str
    event_date: str
    time_window: str
    approved_plan_id: str
    status: str = "CONFIRMED_SIMULATED"


class InvitationRecord(BaseModel):
    operation_id: str
    event_date: str
    invitation_text: str
    recipients: list[str]
    delivery_results: dict[str, str]
    status: str = "SENT_SIMULATED"
