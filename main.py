import random

def generate_persona(archetype, traits):
    """Generates a detailed AI persona based on archetype and traits."""
    backstory = generate_backstory(archetype, traits)
    personality = generate_personality(archetype, traits)
    sample_dialogue = generate_dialogue(personality)
    return {
        "archetype": archetype,
        "traits": traits,
        "backstory": backstory,
        "personality": personality,
        "sample_dialogue": sample_dialogue
    }

def generate_backstory(archetype, traits):
    """Generates a backstory for the persona."""
    locations = ["a bustling metropolis", "a quiet, forgotten village", "a futuristic space station", "a mystical forest", "a desolate wasteland"]
    motivations = ["seeking knowledge", "avenging a past wrong", "protecting the innocent", "achieving ultimate power", "finding a lost artifact"]
    
    location = random.choice(locations)
    motivation = random.choice(motivations)
    
    return f"Born in {location}, this persona is driven by {motivation}. Their past is marked by {random.choice(['a significant loss', 'a great triumph', 'a profound mystery', 'a series of challenges'])}."

def generate_personality(archetype, traits):
    """Generates personality traits for the persona."""
    adjectives = {
        "hero": ["brave", "noble", "compassionate", "determined", "selfless"],
        "villain": ["cunning", "ruthless", "ambitious", "manipulative", "cruel"],
        "neutral": ["curious", "analytical", "calm", "observant", "pragmatic"]
    }
    
    persona_adjectives = adjectives.get(archetype.lower(), adjectives["neutral"]) + traits
    return ", ".join(persona_adjectives)

def generate_dialogue(personality):
    """Generates sample dialogue reflecting the persona's personality."""
    dialogue_starters = {
        "brave": "I will not falter!",
        "noble": "Justice shall prevail.",
        "compassionate": "How can I help?",
        "determined": "There is no turning back.",
        "selfless": "Your needs come before mine.",
        "cunning": "A clever plan is already in motion.",
        "ruthless": "There are no limits to what I will do.",
        "ambitious": "I will achieve greatness.",
        "manipulative": "You will do as I suggest.",
        "cruel": "Your suffering amuses me.",
        "curious": "Tell me more about this.",
        "analytical": "Let me examine the data.",
        "calm": "We must remain composed.",
        "observant": "I have noticed something.",
        "pragmatic": "What is the most efficient solution?"
    }
    
    # Try to pick a starter based on the first trait, otherwise pick a random one
    first_trait = personality.split(", ")[0].lower()
    starter = dialogue_starters.get(first_trait, random.choice(list(dialogue_starters.values())))
    
    return f'"{starter} What do you think?"'

def display_persona(persona):
    """Prints the generated persona details."""
    print("\n--- AI Persona Generated ---")
    print(f"Archetype: {persona['archetype']}")
    print(f"Traits: {persona['traits']}")
    print(f"Backstory: {persona['backstory']}")
    print(f"Personality: {persona['personality']}")
    print(f"Sample Dialogue: {persona['sample_dialogue']}")
    print("--------------------------")

def main():
    print("Welcome to the AI Persona Generator!")
    
    archetype = input("Enter persona archetype (e.g., Hero, Villain, Neutral): ")
    traits_input = input("Enter comma-separated traits (e.g., loyal, cunning, curious): ")
    traits = [trait.strip() for trait in traits_input.split(',') if trait.strip()]
    
    persona = generate_persona(archetype, traits)
    display_persona(persona)

if __name__ == "__main__":
    main()
