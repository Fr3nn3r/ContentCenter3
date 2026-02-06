"""
Content Inventory Schemas for Extraction Pipeline (v2)

Revised to handle:
- Multi-topic content (no single thesis assumption)
- Philosophical/scientific content (ideas, explanations, debates)
- Takes that aren't necessarily contrarian
"""

from pydantic import BaseModel, Field
from typing import Optional
from enum import Enum


# =============================================================================
# ENUMS
# =============================================================================

class SourceType(str, Enum):
    YOUTUBE_TRANSCRIPT = "youtube_transcript"
    PODCAST_TRANSCRIPT = "podcast_transcript"
    GITHUB_REPO = "github_repo"
    CONVERSATION = "conversation"
    LECTURE = "lecture"
    INTERVIEW = "interview"


class ContentRichness(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class HookType(str, Enum):
    QUESTION = "question"
    BOLD_CLAIM = "bold_claim"
    STORY_OPEN = "story_open"
    PAIN_CALLOUT = "pain_callout"
    COUNTERINTUITIVE = "counterintuitive"
    METAPHOR = "metaphor"
    DATA_HOOK = "data_hook"
    MYSTERY = "mystery"
    PROVOCATIVE = "provocative"


class EmotionTag(str, Enum):
    CURIOSITY = "curiosity"
    FEAR = "fear"
    ASPIRATION = "aspiration"
    SURPRISE = "surprise"
    RECOGNITION = "recognition"
    URGENCY = "urgency"
    WONDER = "wonder"
    CONFUSION = "confusion"  # productive confusion
    DELIGHT = "delight"


class EvidenceType(str, Enum):
    QUOTE = "quote"
    METRIC = "metric"
    STUDY = "study"
    EXAMPLE = "example"
    THOUGHT_EXPERIMENT = "thought_experiment"
    ANALOGY = "analogy"
    HISTORICAL = "historical"
    PERSONAL_EXPERIENCE = "personal_experience"


class PositionType(str, Enum):
    """What kind of position is this?"""
    CONTRARIAN = "contrarian"           # challenges conventional wisdom
    SYNTHESIS = "synthesis"             # combines existing ideas
    EXTENSION = "extension"             # builds on established thinking
    PREDICTION = "prediction"           # claim about the future
    INTERPRETATION = "interpretation"   # reading of evidence/events
    PREFERENCE = "preference"           # values-based position
    HYPOTHESIS = "hypothesis"           # speculative, testable


# =============================================================================
# EXTRACTION METADATA
# =============================================================================

class ExtractionMetadata(BaseModel):
    """Traceability metadata for every extracted item."""
    
    timestamp: Optional[str] = Field(
        None, 
        description="Timestamp in transcript (e.g., '15:45')"
    )
    timestamp_end: Optional[str] = Field(
        None,
        description="End timestamp if item spans a range"
    )
    speaker: Optional[str] = Field(
        None,
        description="Speaker name if multi-speaker content"
    )
    idea_cluster: Optional[str] = Field(
        None,
        description="ID linking variants of the same idea"
    )


# =============================================================================
# INVENTORY ITEMS
# =============================================================================

class Hook(BaseModel):
    """Opening lines that grab attention. Verbatim from source."""
    
    quote: str = Field(..., description="Verbatim quote that works as a hook")
    hook_type: HookType
    emotion: EmotionTag
    why_it_works: str = Field(..., description="Brief explanation of why this hooks")
    meta: ExtractionMetadata


class QuotableLine(BaseModel):
    """Standalone quotable lines. Punchy, shareable, verbatim."""
    
    quote: str = Field(..., description="Verbatim quote - must stand alone")
    context: str = Field(..., description="What they were discussing")
    theme: str = Field(..., description="Topic/theme this relates to")
    meta: ExtractionMetadata


class Story(BaseModel):
    """Narrative with setup, tension, and resolution."""
    
    title: str = Field(..., description="Short memorable title")
    setup: str = Field(..., description="The situation/context")
    tension: Optional[str] = Field(None, description="The problem/conflict/challenge")
    turning_point: Optional[str] = Field(None, description="What changed")
    outcome: Optional[str] = Field(None, description="What happened as a result")
    lesson_verbatim: Optional[str] = Field(None, description="Verbatim quote of lesson if stated")
    lesson_implied: Optional[str] = Field(None, description="The takeaway (can be inferred)")
    meta: ExtractionMetadata


class Framework(BaseModel):
    """Named process, mental model, or methodology."""
    
    name: str = Field(..., description="Memorable name (speaker's or extractor-created)")
    name_source: str = Field(..., description="'speaker_named' or 'extractor_named'")
    problem_it_solves: Optional[str] = Field(None, description="What problem this addresses")
    components: list[str] = Field(..., description="The steps/components/elements")
    components_verbatim: bool = Field(..., description="True if verbatim from speaker")
    origin_quote: Optional[str] = Field(None, description="Verbatim quote about origin/why")
    meta: ExtractionMetadata


class Position(BaseModel):
    """
    A stance, argument, or take on something.
    Replaces "ContrarianTake" — contrarian is now just one type.
    """
    
    position: str = Field(..., description="The position/argument being made")
    position_verbatim: Optional[str] = Field(None, description="Verbatim quote if stated cleanly")
    position_type: PositionType = Field(..., description="What kind of position")
    
    # Context for the position
    in_response_to: Optional[str] = Field(
        None, 
        description="What this is responding to (conventional wisdom, another view, a question)"
    )
    reasoning: Optional[str] = Field(None, description="Why they hold this position")
    evidence: Optional[str] = Field(None, description="Supporting evidence")
    evidence_type: Optional[EvidenceType] = None
    
    # For contrarian positions specifically
    conventional_alternative: Optional[str] = Field(
        None,
        description="What most people believe (only if position_type is contrarian)"
    )
    
    meta: ExtractionMetadata


class Idea(BaseModel):
    """
    Abstract concept, theory, or philosophical position.
    For content that isn't tactical/actionable.
    """
    
    idea: str = Field(..., description="The idea/concept/theory")
    idea_verbatim: Optional[str] = Field(None, description="Verbatim quote if stated cleanly")
    
    domain: str = Field(..., description="What field/area this belongs to")
    
    # How they develop the idea
    elaboration: Optional[str] = Field(None, description="How they expand on the idea")
    implications: Optional[list[str]] = Field(None, description="What follows from this idea")
    connections: Optional[list[str]] = Field(None, description="Other ideas this connects to")
    
    # Status of the idea
    is_established: bool = Field(
        ..., 
        description="True if accepted/established, False if speculative/novel"
    )
    attributed_to: Optional[str] = Field(None, description="If they credit someone else")
    
    meta: ExtractionMetadata


class Explanation(BaseModel):
    """
    How something works. Mechanisms, causes, processes.
    """
    
    what: str = Field(..., description="What is being explained")
    explanation: str = Field(..., description="The explanation")
    explanation_verbatim: Optional[str] = Field(None, description="Verbatim if stated cleanly")
    
    # Optional structure
    mechanism: Optional[str] = Field(None, description="The causal mechanism if given")
    analogy_used: Optional[str] = Field(None, description="Analogy they used to explain")
    
    meta: ExtractionMetadata


class Distinction(BaseModel):
    """
    'X is not Y' — important clarifications and differentiations.
    """
    
    term_a: str = Field(..., description="First term/concept")
    term_b: str = Field(..., description="Second term/concept (often confused with A)")
    distinction: str = Field(..., description="How they differ")
    distinction_verbatim: Optional[str] = Field(None, description="Verbatim if stated cleanly")
    why_it_matters: Optional[str] = Field(None, description="Why this distinction is important")
    
    meta: ExtractionMetadata


class OpenQuestion(BaseModel):
    """
    Unresolved questions, areas of uncertainty, things they don't know.
    """
    
    question: str = Field(..., description="The open question")
    question_verbatim: Optional[str] = Field(None, description="Verbatim if asked explicitly")
    
    domain: str = Field(..., description="What field/area this question belongs to")
    why_unresolved: Optional[str] = Field(None, description="Why we don't know the answer yet")
    candidate_answers: Optional[list[str]] = Field(None, description="Possible answers discussed")
    stakes: Optional[str] = Field(None, description="Why answering this matters")
    
    meta: ExtractionMetadata


class Debate(BaseModel):
    """
    Tension between positions. Captures both/all sides.
    """
    
    topic: str = Field(..., description="What the debate is about")
    
    # The sides
    positions: list[str] = Field(..., description="The competing positions (2+)")
    position_holders: Optional[list[str]] = Field(
        None, 
        description="Who holds each position (if attributed)"
    )
    
    # How it's discussed
    strongest_arguments: Optional[dict[str, str]] = Field(
        None, 
        description="Best argument for each position {'position': 'argument'}"
    )
    speaker_stance: Optional[str] = Field(
        None, 
        description="Which position the speaker favors, if any"
    )
    unresolved: bool = Field(..., description="True if presented as genuinely open")
    
    meta: ExtractionMetadata


class ProblemSolution(BaseModel):
    """Specific problem and how they solved it."""
    
    problem: str = Field(..., description="The problem in plain language")
    problem_technical: Optional[str] = Field(None, description="Technical framing if applicable")
    solution: str = Field(..., description="How they solved it")
    solution_verbatim: Optional[str] = Field(None, description="Verbatim if stated cleanly")
    why_it_worked: Optional[str] = Field(None, description="Why this worked")
    
    meta: ExtractionMetadata


class DataPoint(BaseModel):
    """Specific claim backed by evidence."""
    
    claim: str = Field(..., description="The claim being made")
    claim_verbatim: Optional[str] = Field(None, description="Verbatim if stated cleanly")
    evidence: str = Field(..., description="The supporting evidence")
    evidence_type: EvidenceType
    source_cited: Optional[str] = Field(None, description="External source if cited")
    
    meta: ExtractionMetadata


class BeforeAfter(BaseModel):
    """Transformation or contrast."""
    
    before: str
    after: str
    what_changed: str
    before_verbatim: Optional[str] = None
    after_verbatim: Optional[str] = None
    
    meta: ExtractionMetadata


class Lesson(BaseModel):
    """Explicit lesson or piece of wisdom shared."""
    
    lesson: str
    lesson_verbatim: Optional[str] = None
    context: str = Field(..., description="What experience taught them this")
    
    meta: ExtractionMetadata


class TacticalAdvice(BaseModel):
    """Specific, actionable advice."""
    
    advice: str
    advice_verbatim: Optional[str] = None
    context: str = Field(..., description="When/where this applies")
    prerequisite: Optional[str] = Field(None, description="What needs to be true")
    
    meta: ExtractionMetadata


class Analogy(BaseModel):
    """Memorable comparison or metaphor."""
    
    analogy_verbatim: str = Field(..., description="Verbatim quote of the analogy")
    concept_explained: str = Field(..., description="What concept this illuminates")
    why_it_works: Optional[str] = Field(None, description="Why this analogy is effective")
    
    meta: ExtractionMetadata


class Question(BaseModel):
    """Thought-provoking question posed by speaker."""
    
    question_verbatim: str
    context: str = Field(..., description="What prompted this question")
    implicit_answer: Optional[str] = Field(None, description="Answer implied by speaker")
    
    meta: ExtractionMetadata


# =============================================================================
# META SECTION
# =============================================================================

class SourceMeta(BaseModel):
    """Metadata about the source content."""
    
    source_type: SourceType
    title: Optional[str] = None
    speakers: Optional[list[str]] = Field(None, description="All speakers (for multi-speaker)")
    primary_speaker: Optional[str] = Field(None, description="Main speaker if there is one")
    speaker_context: Optional[str] = Field(None, description="Who are these people (1-2 sentences)")
    url: Optional[str] = None
    duration_minutes: Optional[int] = None
    
    # Topics (plural, no single thesis assumption)
    topics: list[str] = Field(..., description="All major topics covered")
    primary_topic: Optional[str] = Field(None, description="Main topic if there is one")
    
    tone: str = Field(
        ...,
        description="'tactical' | 'philosophical' | 'storytelling' | 'debate' | 'educational' | 'exploratory' | 'technical'"
    )
    content_richness: ContentRichness
    richness_notes: Optional[str] = None


class CentralArgument(BaseModel):
    """
    A central argument or thesis (if one exists).
    Optional and can be multiple.
    """
    
    argument: str = Field(..., description="One-sentence summary")
    argument_verbatim: Optional[str] = Field(None, description="Verbatim if stated explicitly")
    scope: Optional[str] = Field(None, description="What portion of content this covers")
    
    meta: ExtractionMetadata


# =============================================================================
# COMPLETE INVENTORY
# =============================================================================

class ContentInventory(BaseModel):
    """
    Complete content inventory extracted from a single source.
    Universal interface between extraction and generation.
    """
    
    # Meta
    meta: SourceMeta
    
    # Central arguments (optional, can be empty, can be multiple)
    central_arguments: list[CentralArgument] = Field(default_factory=list)
    
    # Attention grabbers
    hooks: list[Hook] = Field(default_factory=list)
    quotable_lines: list[QuotableLine] = Field(default_factory=list)
    
    # Narrative content
    stories: list[Story] = Field(default_factory=list)
    
    # Structured thinking
    frameworks: list[Framework] = Field(default_factory=list)
    
    # Positions and ideas (the philosophical/intellectual meat)
    positions: list[Position] = Field(default_factory=list)
    ideas: list[Idea] = Field(default_factory=list)
    explanations: list[Explanation] = Field(default_factory=list)
    distinctions: list[Distinction] = Field(default_factory=list)
    debates: list[Debate] = Field(default_factory=list)
    open_questions: list[OpenQuestion] = Field(default_factory=list)
    
    # Problem/solution
    problem_solutions: list[ProblemSolution] = Field(default_factory=list)
    
    # Evidence and data
    data_points: list[DataPoint] = Field(default_factory=list)
    
    # Transformations
    before_afters: list[BeforeAfter] = Field(default_factory=list)
    
    # Wisdom and advice
    lessons: list[Lesson] = Field(default_factory=list)
    tactical_advice: list[TacticalAdvice] = Field(default_factory=list)
    
    # Language and framing
    analogies: list[Analogy] = Field(default_factory=list)
    questions: list[Question] = Field(default_factory=list)
    
    # Variant tracking
    idea_clusters: Optional[dict[str, list[str]]] = Field(
        None,
        description="Maps cluster_id to list of item references"
    )
    
    # Quality signals
    extraction_notes: Optional[str] = None
