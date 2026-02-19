from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field, field_validator

from .layers import Layer


class CanonStatusHeader(BaseModel):
    layer: Layer
    intended_directory: str
    promotion_date: Optional[str] = None


class ComplianceDeclaration(BaseModel):
    applicable_rule_files: list[str]
    compliance_status: str  # "VERIFIED" | "FAILED" | "PENDING"

    @field_validator("compliance_status")
    @classmethod
    def validate_status(cls, v: str) -> str:
        allowed = {"VERIFIED", "FAILED", "PENDING"}
        if v not in allowed:
            raise ValueError(f"compliance_status must be one of {allowed}, got {v!r}")
        return v


class NPCNegotiationProfile(BaseModel):
    starting_intent: int = Field(ge=1, le=6)
    patience: str
    trust_cap: Optional[str] = None
    preferred_style: str
    primary_defense: str


class NPCProfile(BaseModel):
    # A. Identity
    name: str
    title_role: str
    faction_affiliations: list[str]
    location: str
    public_reputation: str
    secret_reputation: Optional[str] = None
    # B. Competence & Disposition
    competence_level: str
    temperament: str
    risk_tolerance: str
    decision_making_style: str
    # C. Knowledge & Beliefs
    knows: list[str]
    believes: list[str]
    blind_spots: list[str]
    # D. Motivations & Pitfalls
    primary_motivations: list[str]
    primary_pitfalls: list[str]
    secondary_drives: list[str] = Field(default_factory=list)
    # E. Negotiation Profile
    negotiation: NPCNegotiationProfile
    # F. Deception & Reputation
    tolerance_for_lies: str
    reaction_to_known_liars: str
    verification_habits: str
    reputation_tags: list[str] = Field(default_factory=list)
    # G. Enchantment
    charm_tolerance: str
    reaction_when_charmed: str
    # H. Resources
    magical_resources: list[str] = Field(default_factory=list)
    mundane_resources: list[str] = Field(default_factory=list)
    # I. Failure modes
    failure_modes: list[str]
    # J. Baseline behavior
    default_actions_this_arc: str
    likely_reactions: str
    probable_outcome_if_unopposed: str
    # K. Divergence log (starts empty on generation)
    player_interactions: list[str] = Field(default_factory=list)
    # M. Epistemic
    primary_belief: str
    breaking_revelation: str
    response_mode: str
    simulation_notes: str
    # Metadata
    canon_status: CanonStatusHeader
    compliance: Optional[ComplianceDeclaration] = None
    arc: str
    location_key: str


class FactionInternalElement(BaseModel):
    """Represents one of Good / Bad / Ugly within a faction (No Monolith rule)."""
    description: str
    what_they_protect_or_want: str
    lines_they_wont_cross: Optional[str] = None
    what_would_flip_them: Optional[str] = None


class FactionProfile(BaseModel):
    name: str
    public_face: str
    hidden_nature: Optional[str] = None
    primary_territory: str
    short_term_goals: list[str]
    mid_term_goals: list[str]
    long_term_goals: list[str]
    good: FactionInternalElement
    bad: FactionInternalElement
    ugly: FactionInternalElement
    canon_status: CanonStatusHeader
    compliance: Optional[ComplianceDeclaration] = None
    arc: str


class CanonEntry(BaseModel):
    """A single authoritative world fact in the Canon layer."""
    title: str
    content: str
    canon_status: CanonStatusHeader
    compliance: ComplianceDeclaration
    tags: list[str] = Field(default_factory=list)
    contradicts: list[str] = Field(default_factory=list)  # titles of conflicting canon entries
