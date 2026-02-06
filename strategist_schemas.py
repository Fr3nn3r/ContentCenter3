"""
LinkedIn Strategist Output Schemas

Defines the post queue structure that the strategist produces.
Heavy emphasis on hook selection and quality.
"""

from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


# =============================================================================
# ENUMS
# =============================================================================

class LinkedInFormat(str, Enum):
    """LinkedIn post formats"""
    CONTRARIAN = "contrarian"           # Challenges conventional wisdom
    STORY_LESSON = "story_lesson"       # Personal narrative with earned insight
    FRAMEWORK = "framework"             # Named process, step-by-step method
    LISTICLE = "listicle"               # Grouped items (tactics, lessons, stats)
    OBSERVATION = "observation"         # Pattern/insight without requiring opposition
    THIS_VS_THAT = "this_vs_that"       # Clear contrast, before/after


class HookSource(str, Enum):
    """Where the hook came from in the inventory"""
    HOOKS = "hooks"                     # Explicit hook extraction
    QUOTABLE_LINE = "quotable_line"     # Punchy quote repurposed
    STORY_OPENING = "story_opening"     # Story setup as hook
    POSITION_CLAIM = "position_claim"   # Bold claim from position
    QUESTION = "question"               # Question from inventory
    DATA_POINT = "data_point"           # Surprising stat
    DISTINCTION = "distinction"         # "X is not Y" opener
    SYNTHESIZED = "synthesized"         # Strategist-created from item content


class HookStyle(str, Enum):
    """Hook approach/style"""
    BOLD_CLAIM = "bold_claim"           # "X is broken."
    QUESTION = "question"               # "Why do most startups fail at hiring?"
    STORY_OPEN = "story_open"           # "Three years ago, I made a $2M mistake."
    PAIN_CALLOUT = "pain_callout"       # "You're losing deals and don't know why."
    COUNTERINTUITIVE = "counterintuitive"  # "The best founders don't fundraise."
    DATA_LEAD = "data_lead"             # "73% of Series A companies fail within 2 years."
    PATTERN = "pattern"                 # "I've seen this mistake 100 times."
    CONFESSION = "confession"           # "I used to believe X. I was wrong."


class PostStrength(str, Enum):
    """Overall post viability"""
    HIGH = "high"           # Strong standalone, good hook, clear value
    MEDIUM = "medium"       # Viable but has weaknesses
    LOW = "low"             # Weak, likely skip


class DropReason(str, Enum):
    """Why an item didn't make the queue"""
    TOO_ABSTRACT = "too_abstract"
    NO_EVIDENCE = "no_evidence"
    NO_HOOK_ANGLE = "no_hook_angle"
    TOO_GENERIC = "too_generic"
    NEEDS_PREREQUISITE = "needs_prerequisite"
    NO_CLEAR_STAKES = "no_clear_stakes"
    REDUNDANT = "redundant"             # Covered by another post
    THIN = "thin"                       # Just not enough there


# =============================================================================
# HOOK SCHEMAS
# =============================================================================

class HookOption(BaseModel):
    """A potential hook for a post"""
    
    hook_text: str = Field(
        ..., 
        description="The actual hook text (verbatim or synthesized)"
    )
    hook_style: HookStyle
    source: HookSource
    source_ref: str = Field(
        ...,
        description="Reference to inventory item (e.g., 'hooks[2]', 'quotable_lines[0]')"
    )
    is_verbatim: bool = Field(
        ...,
        description="True if hook_text is verbatim from source, False if adapted"
    )
    
    # Quality signals
    strength: PostStrength
    strength_rationale: str = Field(
        ...,
        description="Why this hook is rated this strength"
    )
    
    # How it works
    emotion_triggered: str = Field(
        ...,
        description="Primary emotion: curiosity, surprise, recognition, fear, aspiration"
    )
    why_it_works: str


class HookRecommendation(BaseModel):
    """Hook recommendation for a specific post"""
    
    primary: HookOption = Field(
        ...,
        description="Recommended hook"
    )
    alternatives: list[HookOption] = Field(
        default_factory=list,
        description="Other viable hooks (max 2)"
    )
    
    hook_notes: Optional[str] = Field(
        None,
        description="Any notes on hook selection or adaptation needed"
    )


# =============================================================================
# POST QUEUE ITEM
# =============================================================================

class ItemReference(BaseModel):
    """Reference to an inventory item"""
    ref: str = Field(..., description="e.g., 'stories[0]', 'positions[2]'")
    role: str = Field(..., description="How this item is used: 'primary', 'supporting', 'evidence', 'example'")


class PostQueueItem(BaseModel):
    """A single post in the queue"""
    
    post_id: str = Field(..., description="Unique ID for this post")
    
    # Format assignment
    format: LinkedInFormat
    format_rationale: str = Field(
        ...,
        description="Why this format was chosen"
    )
    
    # Content assembly
    primary_item: ItemReference = Field(
        ...,
        description="Main inventory item driving this post"
    )
    supporting_items: list[ItemReference] = Field(
        default_factory=list,
        description="Additional items combined into this post"
    )
    
    # Hook recommendation (heavy emphasis)
    hook: HookRecommendation
    
    # Post summary
    post_premise: str = Field(
        ...,
        description="One sentence: what is this post about?"
    )
    post_payoff: str = Field(
        ...,
        description="One sentence: what does the reader get?"
    )
    
    # Quality assessment
    strength: PostStrength
    strength_rationale: str
    
    # Weaknesses to address
    weaknesses: list[str] = Field(
        default_factory=list,
        description="Any weaknesses the generator should address"
    )
    
    # Priority (for ordering)
    priority_score: int = Field(
        ...,
        ge=1,
        le=10,
        description="1-10, higher is more promising"
    )
    priority_rationale: str


class ListicleGroup(BaseModel):
    """Auto-grouped items that form a listicle"""
    
    theme: str = Field(..., description="Unifying theme")
    items: list[ItemReference] = Field(
        ...,
        description="Items in this group (3-7)"
    )
    suggested_title: str = Field(
        ...,
        description="Working title for the listicle"
    )
    
    # Quality
    coherence: str = Field(
        ...,
        description="Why these items belong together"
    )
    strength: PostStrength


class DroppedItem(BaseModel):
    """Item that didn't make the queue"""
    
    item_ref: str = Field(..., description="e.g., 'positions[3]'")
    reason: DropReason
    reason_detail: str = Field(
        ...,
        description="Specific explanation"
    )
    salvageable: bool = Field(
        ...,
        description="Could this be rescued with enrichment?"
    )
    salvage_suggestion: Optional[str] = Field(
        None,
        description="How to salvage if possible"
    )


# =============================================================================
# COMPLETE STRATEGIST OUTPUT
# =============================================================================

class LinkedInStrategyOutput(BaseModel):
    """Complete output from the LinkedIn strategist"""
    
    # Inventory summary
    source_summary: str = Field(
        ...,
        description="Brief summary of what was in the inventory"
    )
    total_items_reviewed: int
    
    # Main output: the post queue
    post_queue: list[PostQueueItem] = Field(
        ...,
        description="All viable posts, ordered by priority"
    )
    
    # Auto-grouped listicles (subset of post_queue, but useful to see grouping logic)
    listicle_groups: list[ListicleGroup] = Field(
        default_factory=list,
        description="How items were grouped into listicles"
    )
    
    # What didn't make it
    dropped_items: list[DroppedItem] = Field(
        default_factory=list,
        description="Items that didn't qualify"
    )
    
    # Overall assessment
    inventory_quality: str = Field(
        ...,
        description="Overall assessment of inventory richness for LinkedIn"
    )
    top_opportunities: list[str] = Field(
        ...,
        description="2-3 sentence summary of best content opportunities"
    )
    gaps: list[str] = Field(
        default_factory=list,
        description="What's missing that would make this content better"
    )
