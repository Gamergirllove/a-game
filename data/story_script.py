"""
Story dialogue script for Elements of Love.
Format: list of (speaker, text) tuples per scene.
Scenes keyed by (chapter, scene_id).
"""

STORY = {
    # ---------------------------------------------------------------
    # Chapter 1 — Matter Meadow
    # ---------------------------------------------------------------
    (1, "intro"): [
        ("TEACHER", "Welcome to Periodic Academy! Today we explore the world of matter!"),
        ("TEACHER", "Matter is everything around you — anything that has mass and takes up space."),
        ("TEACHER", "There are four states: solid, liquid, gas, and plasma. Let's discover them!"),
        ("JAMIE",   "Hi! I'm Jamie. Are you new here? I can show you around!"),
        ("ALEX",    "That would be... really nice. I'm Alex."),
        ("JAMIE",   "Great! Let's start with the basics. Do you know the states of matter?"),
        ("ALEX",    "A little. I know ice is solid and water is liquid..."),
        ("JAMIE",   "Exactly! And when water boils it becomes steam — that's gas. You're a natural!"),
    ],
    (1, "hint"): [
        ("JAMIE", "Remember: physical changes don't create new substances. Melting ice is still H2O!"),
        ("JAMIE", "Chemical changes make something entirely new. Burning is a great example."),
    ],
    (1, "exit"): [
        ("JAMIE", "You did great out there, Alex! The Matter Meadow is safe."),
        ("ALEX",  "Thanks to you. I wouldn't have known where to start."),
        ("JAMIE", "Stick with me. We've got five more chapters to go!"),
    ],

    # ---------------------------------------------------------------
    # Chapter 2 — Atomic Forest
    # ---------------------------------------------------------------
    (2, "intro"): [
        ("JAMIE", "I've been studying atomic theory for years, but... it's a lot more fun explaining it to someone."),
        ("ALEX",  "You're a really good teacher, Jamie."),
        ("JAMIE", "*blushes* Th-thanks. You're a quick learner. Ready to explore the Atomic Forest?"),
        ("ALEX",  "With you? Absolutely."),
        ("JAMIE", "The forest is full of Ion Imps — electrons gone rogue. Watch out!"),
        ("JAMIE", "Each atom has a nucleus in the center — protons and neutrons packed together."),
        ("ALEX",  "And the electrons orbit around the outside?"),
        ("JAMIE", "Sort of — they exist in energy shells. You really do catch on fast."),
    ],
    (2, "hint"): [
        ("JAMIE", "The atomic number = number of protons. That's what makes each element unique!"),
        ("JAMIE", "Isotopes have the same protons but different neutrons. Same element, different mass!"),
    ],
    (2, "exit"): [
        ("ALEX",  "We cleared the whole forest!"),
        ("JAMIE", "Together we make a great team. Like... protons and neutrons in a nucleus."),
        ("ALEX",  "Was that a chemistry pickup line?"),
        ("JAMIE", "Maybe. Did it work?"),
    ],

    # ---------------------------------------------------------------
    # Chapter 3 — Periodic Plains
    # ---------------------------------------------------------------
    (3, "intro"): [
        ("JAMIE", "Today's your lucky day — I made you something."),
        ("ALEX",  "What is it?"),
        ("JAMIE", "A carbon pendant. Carbon is the basis of all life. Like... how you're the basis of my..."),
        ("JAMIE", "...anyway! Let's collect those elements!"),
        ("ALEX",  "Jamie... did you just almost say something?"),
        ("JAMIE", "The periodic table has 118 elements! Groups go down, periods go across. Focus!"),
        ("ALEX",  "Right. Elements. Focusing. Totally not thinking about that pendant."),
    ],
    (3, "hint"): [
        ("JAMIE", "Elements in the same group share similar properties — same number of outer electrons!"),
        ("JAMIE", "Noble gases like Helium and Neon are super stable. Full outer shells = happy atoms."),
    ],
    (3, "exit"): [
        ("JAMIE", "We collected all the elements! You're incredible, Alex."),
        ("ALEX",  "We collected them. This was a team effort."),
        ("JAMIE", "...I'm keeping that pendant. Just so you know."),
    ],

    # ---------------------------------------------------------------
    # Chapter 4 — Bond Bay
    # ---------------------------------------------------------------
    (4, "intro"): [
        ("JAMIE", "You know what's interesting about ionic bonds? Opposite charges attract."),
        ("ALEX",  "...Are you talking about chemistry or something else?"),
        ("JAMIE", "Maybe both."),
        ("ALEX",  "Jamie..."),
        ("JAMIE", "The bay is filled with Bond Breakers — chemical compounds gone unstable!"),
        ("JAMIE", "Ionic bonds transfer electrons. Covalent bonds share them. Both are beautiful in their own way."),
        ("ALEX",  "Like different kinds of partnerships?"),
        ("JAMIE", "Exactly like that."),
    ],
    (4, "hint"): [
        ("JAMIE", "Remember: metals + nonmetals = ionic. Two nonmetals = covalent. Simple!"),
        ("JAMIE", "Water is covalent — oxygen and hydrogen share electrons. It's why water is so special."),
    ],
    (4, "exit"): [
        ("ALEX",  "The bay is stable again. Those Bond Breakers were tough."),
        ("JAMIE", "But we held together. Like a covalent bond."),
        ("ALEX",  "That's the sweetest chemistry metaphor I've ever heard."),
        ("JAMIE", "I have more where that came from."),
    ],

    # ---------------------------------------------------------------
    # Chapter 5 — Reaction Ruins
    # ---------------------------------------------------------------
    (5, "intro"): [
        ("JAMIE", "Alex... I need to tell you something."),
        ("ALEX",  "What is it?"),
        ("JAMIE", "Ever since we started working together... I feel like a whole new compound. Like you changed my formula."),
        ("ALEX",  "Jamie... I feel the same way."),
        ("JAMIE", "Really?"),
        ("ALEX",  "Really. You + Me → something completely new. A synthesis reaction of the heart."),
        ("JAMIE", "...That was the nerdiest thing anyone has ever said to me. I love it. I love you."),
        ("ALEX",  "I love you too, Jamie."),
        ("JAMIE", "Now let's go save these ruins before I start crying in front of the Reaction Renegades."),
    ],
    (5, "hint"): [
        ("JAMIE", "Synthesis: A + B → AB. Things come together. Like us!"),
        ("JAMIE", "Decomposition: AB → A + B. The opposite. Always balance your equations!"),
    ],
    (5, "exit"): [
        ("JAMIE", "The ruins are restored! One more chapter, Alex."),
        ("ALEX",  "Together to the end."),
        ("JAMIE", "Always."),
    ],

    # ---------------------------------------------------------------
    # Chapter 6 — Acid/Base Kingdom
    # ---------------------------------------------------------------
    (6, "intro"): [
        ("JAMIE", "The Chaos Compound is unstable! It's too acidic!"),
        ("ALEX",  "We need to neutralize it! Acid + Base = Salt + Water!"),
        ("JAMIE", "Together?"),
        ("ALEX",  "Always together."),
        ("JAMIE", "The whole academy is at stake. The Chaos Compound's pH is dropping dangerously!"),
        ("ALEX",  "What happens if it reaches zero?"),
        ("JAMIE", "Total dissolution. Everything dissolves. We have to stop it NOW."),
    ],
    (6, "hint"): [
        ("JAMIE", "Acids release H+ ions. Bases release OH- ions. Together they neutralize!"),
        ("JAMIE", "pH below 7 = acidic. pH above 7 = basic. pH 7 = neutral. Like pure water!"),
    ],
    (6, "boss_defeated"): [
        ("JAMIE", "We did it! The academy is safe!"),
        ("ALEX",  "We make a good team."),
        ("JAMIE", "The best reaction I've ever been part of."),
        ("ALEX",  "So... what happens after we graduate?"),
        ("JAMIE", "I was thinking... we keep reacting. You and me. Forever."),
        ("ALEX",  "That sounds like the most stable compound imaginable."),
        ("JAMIE", "Noble-gas stable."),
    ],

    # ---------------------------------------------------------------
    # NPC dialogue (non-chapter-specific)
    # ---------------------------------------------------------------
    "teacher_roam": [
        ("TEACHER", "Remember: matter can change form but never be created or destroyed!"),
        ("TEACHER", "The periodic table is one of humanity's greatest intellectual achievements!"),
        ("TEACHER", "Chemistry is the language of the universe. Learn it well!"),
    ],
    "student_npc_1": [
        ("STUDENT", "Hey! Have you seen Jamie? They've been tutoring me on atomic structure."),
        ("STUDENT", "Jamie really knows their stuff. You two make a great lab pair!"),
    ],
    "student_npc_2": [
        ("STUDENT", "I heard the Chaos Compound in chapter 6 is really tough. Good luck!"),
        ("STUDENT", "Tip: answer the quiz questions fast — the renegades don't wait!"),
    ],
}

# Hint messages Jamie shows during quiz combat (per chapter)
QUIZ_HINTS = {
    1: [
        "Physical change = same substance, just different form!",
        "Chemical change = new substance formed!",
        "States of matter: solid, liquid, gas, plasma!",
    ],
    2: [
        "Atomic number = number of protons!",
        "Mass number = protons + neutrons!",
        "Electrons are negative, protons are positive!",
    ],
    3: [
        "Same group = same outer electrons = similar properties!",
        "Periods go left to right, groups go top to bottom!",
        "Noble gases have full outer shells — very stable!",
    ],
    4: [
        "Ionic: metal + nonmetal, electrons TRANSFER!",
        "Covalent: nonmetal + nonmetal, electrons SHARED!",
        "Gaining electrons = negative ion (anion)!",
    ],
    5: [
        "Synthesis: two things combine into one!",
        "Decomposition: one thing splits into two!",
        "Catalysts speed up reactions without being consumed!",
    ],
    6: [
        "Acids have pH < 7, bases have pH > 7!",
        "Neutralization: acid + base → salt + water!",
        "Litmus turns red in acid, blue in base!",
    ],
}
