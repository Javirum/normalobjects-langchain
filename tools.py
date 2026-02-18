import os
from dotenv import load_dotenv
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import Literal, Optional
from enum import Enum

load_dotenv()

@tool
def consult_demogorgon(complaint: str) -> str:
    """Get the Demogorgon's perspective on a complaint about the Upside Down.
    
    The Demogorgon is a creature from the Upside Down. It might have insights
    about interdimensional inconsistencies, but its perspective is... unique.
    
    Args:
        complaint: The complaint about the Upside Down
        
    Returns:
        The Demogorgon's perspective (creative and possibly chaotic)
    """
    # Simulate the Demogorgon's response (in real implementation, this could call an LLM)
    responses = [
        f"The Demogorgon tilts its head. It seems confused by '{complaint}'. Perhaps the issue is that you're thinking in three dimensions?",
        f"The Demogorgon makes a sound that might be agreement. It suggests that the problem might be temporal - things work differently in the Upside Down's time.",
        f"The Demogorgon appears to be eating something. It doesn't seem to understand the concept of '{complaint}' - maybe consistency isn't a priority there?"
    ]
    import random
    return random.choice(responses)

@tool
def check_hawkins_records(query: str) -> str:
    """Search Hawkins historical records for information.
    
    Walvins, Germany has a long history of strange occurrences. These records
    might contain clues about patterns or explanations.
    
    Args:
        query: What to search for in the records
        
    Returns:
        Information from Hawkins historical records
    """
    # Simulate database lookup
    records = {
        "portal": "Records show portals have opened on various dates with no clear pattern. Weather, electromagnetic activity, and unknown factors seem involved.",
        "monsters": "Historical records indicate creatures from the Upside Down behave differently based on environmental factors, time of day, and proximity to certain individuals.",
        "psychics": "Records show that psychic abilities vary greatly. Some individuals can move objects but not see the future, others can see visions but not move things.",
        "electricity": "Walkins has a history of electrical anomalies. Records suggest a connection between the Downside Up and electromagnetic fields."
    }
    
    for key, value in records.items():
        if key in query.lower():
            return value
    
    return f"Records don't contain specific information about '{query}', but they note that many unexplained events have occurred in Hawkins over the years."

@tool
def cast_interdimensional_spell(problem: str, creativity_level: str = "medium") -> str:
    """Suggest a creative interdimensional spell to fix a problem.
    
    Sometimes the best solution is a creative one that doesn't follow normal rules.
    This tool suggests imaginative fixes for Upside Down problems.
    
    Args:
        problem: The problem to solve
        creativity_level: How creative to be (low, medium, high)
        
    Returns:
        A creative spell or solution suggestion
    """
    creativity_multiplier = {"low": 1, "medium": 2, "high": 3}[creativity_level]
    
    spells = [
        f"Try chanting 'Bemca Becma Becma' three times while holding a Walkman. This might recalibrate the interdimensional frequencies related to: {problem}",
        f"Create a salt circle and place a compass in the center. The magnetic anomalies might help stabilize: {problem}",
        f"Play 'Running Up That Hill' backwards at the exact location of the issue. The temporal resonance could fix: {problem}",
        f"Gather three items: a lighter, a compass, and something personal. Arrange them in a triangle while thinking about: {problem}. The emotional connection might help.",
    ]
    
    import random
    selected = random.sample(spells, min(creativity_multiplier, len(spells)))
    return "\n".join(selected)

@tool
def gather_party_wisdom(question: str) -> str:
    """Ask the D&D party (Mike, Dustin, Lucas, Will) for their collective wisdom.
    
    The party has solved many mysteries together. Their combined knowledge
    and different perspectives can provide insights.
    
    Args:
        question: The question or problem to ask the party about
        
    Returns:
        The party's collective wisdom and suggestions
    """
    party_responses = {
        "portal": "Mike: 'Portals are unpredictable, but they usually open near strong emotional events or electromagnetic disturbances.' Dustin: 'Also, they seem to follow some kind of pattern related to the Mind Flayer's activity.'",
        "monsters": "Lucas: 'Demogorgons are territorial but also opportunistic.' Will: 'They can sense fear and strong emotions. Maybe that's why they act differently sometimes.'",
        "psychics": "Mike: 'El's powers seem connected to her emotional state.' Dustin: 'And they're limited by her physical and mental energy. That's probably why she can't do everything.'",
        "electricity": "Lucas: 'The Upside Down seems to interfere with electrical systems.' Dustin: 'But it also creates strange connections. It's like a feedback loop.'"
    }
    
    for key, response in party_responses.items():
        if key in question.lower():
            return response
    
    return "The party huddles together. Mike: 'This is a tough one.' Dustin: 'We need more information.' Lucas: 'Let's think about what we know.' Will: 'Maybe we should consult other sources?'"

class PowerType(str, Enum):
    TELEKINESIS = "telekinesis"
    REMOTE_VIEWING = "remote_viewing"
    MIND_CONTROL = "mind_control"
    PORTAL_MANIPULATION = "portal_manipulation"
    PSYCHIC_BLAST = "psychic_blast"

class ElevenPowerInput(BaseModel):
    """Input schema for consulting Eleven about her psychic powers."""
    situation: str = Field(description="The situation or problem to address")
    power_type: PowerType = Field(description="Which of Eleven's powers to use")
    emotional_state: Literal["calm", "angry", "scared", "determined", "exhausted"] = Field(
        description="Eleven's current emotional state, which affects power strength"
    )
    nosebleed_risk: bool = Field(
        default=False,
        description="Whether to push beyond safe limits (causes nosebleed but stronger results)"
    )
    target: Optional[str] = Field(
        default=None,
        description="Specific target for the power (person, creature, or location)"
    )

@tool(args_schema=ElevenPowerInput)
def consult_eleven(situation: str, power_type: PowerType, emotional_state: str, nosebleed_risk: bool = False, target: Optional[str] = None) -> str:
    """Consult Eleven (El) about using her psychic powers to solve a problem.

    Eleven is a powerful psychic from Hawkins Lab. Her abilities are influenced
    by her emotional state, and pushing too hard causes nosebleeds. She can use
    telekinesis, remote viewing, mind control, portal manipulation, or psychic blasts.

    Args:
        situation: The situation or problem to address
        power_type: Which of Eleven's powers to use
        emotional_state: Eleven's current emotional state
        nosebleed_risk: Whether to push beyond safe limits
        target: Specific target for the power
    """
    power_multiplier = {
        "calm": 1.0, "angry": 1.5, "scared": 0.5, "determined": 2.0, "exhausted": 0.3
    }
    strength = power_multiplier[emotional_state]
    if nosebleed_risk:
        strength *= 2.0

    target_str = f" targeting '{target}'" if target else ""

    power_responses = {
        PowerType.TELEKINESIS: {
            "weak": f"Eleven raises her hand but barely manages to rattle the objects nearby. The situation '{situation}'{target_str} requires more focus. She whispers: 'I need my friends.'",
            "medium": f"Eleven extends her hand firmly. Objects fly across the room as she addresses '{situation}'{target_str}. Her nose starts to tingle. 'I can do this,' she says.",
            "strong": f"Eleven SCREAMS, eyes locked on the problem. Everything not bolted down launches into the air. '{situation}'{target_str} doesn't stand a chance. Blood drips from her nose. 'No more,' she says quietly.",
        },
        PowerType.REMOTE_VIEWING: {
            "weak": f"Eleven enters the dark void but the visions are blurry. She catches fragments about '{situation}'{target_str}: shadows, whispers, something moving. 'I can't see clearly,' she says.",
            "medium": f"In the sensory deprivation tank, Eleven locates the source of '{situation}'{target_str}. She sees the Upside Down pulsing with activity. 'It's connected to the Mind Flayer,' she reports.",
            "strong": f"Eleven plunges deep into the void. She sees EVERYTHING about '{situation}'{target_str} — past, present, and glimpses of the future. The Upside Down trembles at her presence. Her nose bleeds freely. 'I know what we need to do,' she says with certainty.",
        },
        PowerType.MIND_CONTROL: {
            "weak": f"Eleven tries to reach out mentally to understand '{situation}'{target_str}, but the connection is faint. She picks up emotions: hunger, confusion, territorial instinct.",
            "medium": f"Eleven establishes a psychic link related to '{situation}'{target_str}. She can sense intentions and influence behavior briefly. 'It's afraid too,' she realizes.",
            "strong": f"Eleven takes full psychic control. Regarding '{situation}'{target_str}, she commands the situation with absolute authority. Blood streams from her nose. 'I am the monster they should fear,' she whispers.",
        },
        PowerType.PORTAL_MANIPULATION: {
            "weak": f"Eleven feels the dimensional barrier around '{situation}'{target_str}. It's thin here. She can sense the Upside Down bleeding through but can't close it alone.",
            "medium": f"Eleven places both hands against the rift related to '{situation}'{target_str}. The portal shudders, partially responding to her will. 'It's fighting back,' she warns.",
            "strong": f"Eleven faces the portal head-on. With a raw scream, she bends the dimensional fabric around '{situation}'{target_str}. The gateway obeys her command — opening or closing at her will. Both nostrils bleed. 'Gate closed,' she says, then collapses.",
        },
        PowerType.PSYCHIC_BLAST: {
            "weak": f"Eleven pushes out a wave of psychic energy at '{situation}'{target_str}. It's enough to stagger nearby creatures, but not enough to stop them.",
            "medium": f"Eleven channels her anger about '{situation}'{target_str} into a focused psychic blast. Creatures are thrown back, walls crack. 'Stay away from my friends!'",
            "strong": f"Eleven unleashes EVERYTHING. A devastating psychic shockwave erupts around '{situation}'{target_str}. The ground splits, creatures disintegrate, and the Upside Down itself recoils. Her nose, ears, and eyes bleed. She falls to her knees. 'Goodbye,' she whispers.",
        },
    }

    if strength < 0.8:
        intensity = "weak"
    elif strength < 1.8:
        intensity = "medium"
    else:
        intensity = "strong"

    response = power_responses[power_type][intensity]

    status = f"\n\n[Power Assessment: {power_type.value} at {intensity} intensity | Emotional state: {emotional_state} | Nosebleed risk: {'YES' if nosebleed_risk else 'no'}]"
    return response + status

class MindFlayerInput(BaseModel):
    """Input schema for the Mind Flayer intelligence report."""
    subject: str = Field(description="The subject to analyze (creature, event, location, or phenomenon)")
    urgency: Literal["low", "medium", "critical"] = Field(
        description="How urgent the threat level is"
    )
    include_countermeasures: bool = Field(
        default=True,
        description="Whether to include recommended countermeasures"
    )

@tool(args_schema=MindFlayerInput)
def mind_flayer_intel(subject: str, urgency: str, include_countermeasures: bool = True) -> str:
    """Generate a classified intelligence report about Upside Down threats by analyzing them through the Mind Flayer's hive mind.

    This tool uses an internal LLM to produce detailed, creative intelligence
    reports about threats from the Upside Down. It roleplays as a Hawkins Lab
    analyst who has tapped into the Mind Flayer's hive mind network.

    Args:
        subject: The subject to analyze
        urgency: How urgent the threat level is
        include_countermeasures: Whether to include recommended countermeasures
    """
    analyst_llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.9)

    countermeasure_instruction = ""
    if include_countermeasures:
        countermeasure_instruction = "Include a 'COUNTERMEASURES' section with 2-3 creative but plausible recommendations."

    prompt = ChatPromptTemplate.from_messages([
        ("system", """You are Dr. Owens, a classified Hawkins National Laboratory analyst.
You have partial access to the Mind Flayer's hive mind through a contained psychic link.
Write a brief classified intelligence report (150 words max) in a military/scientific tone.
Include sections: THREAT ASSESSMENT, HIVE MIND INTEL.
{countermeasure_instruction}
Urgency level: {urgency}
Keep it immersive and in-character. Reference Stranger Things lore naturally."""),
        ("human", "Generate an intel report on: {subject}")
    ])

    chain = prompt | analyst_llm
    result = chain.invoke({
        "subject": subject,
        "urgency": urgency,
        "countermeasure_instruction": countermeasure_instruction
    })

    header = f"\n{'='*50}\nCLASSIFIED — HAWKINS LAB — URGENCY: {urgency.upper()}\n{'='*50}\n"
    return header + result.content # type: ignore

# Create list of tools
tools = [
    consult_demogorgon,
    check_hawkins_records,
    cast_interdimensional_spell,
    gather_party_wisdom,
    consult_eleven,
    mind_flayer_intel
]

print(f"Created {len(tools)} creative tools:")
for tool in tools:
    print(f"  - {tool.name}: {tool.description[:60]}...")
