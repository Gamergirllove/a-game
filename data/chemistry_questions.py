"""
Chemistry quiz questions for Elements of Love.
Each question: (question_text, [options], correct_index_0based)
"""

CHAPTER_QUESTIONS = {
    1: [  # Matter Meadow
        (
            "Ice melting into water is a ___ change?",
            ["Physical", "Chemical", "Nuclear", "Biological"],
            0
        ),
        (
            "Burning wood is a ___ change?",
            ["Chemical", "Physical", "Nuclear", "Electrical"],
            0
        ),
        (
            "Water (H2O) in gas form is called?",
            ["Steam/Water Vapor", "Ice", "Plasma", "Magma"],
            0
        ),
        (
            "Which is NOT a state of matter?",
            ["Electricity", "Solid", "Liquid", "Gas"],
            0
        ),
        (
            "Density is defined as?",
            ["Mass divided by volume", "Volume times mass",
             "Weight minus volume", "Pressure over area"],
            0
        ),
        (
            "Salt dissolving in water is a ___ change?",
            ["Physical", "Chemical", "Nuclear", "Atomic"],
            0
        ),
        (
            "Which state of matter has a definite shape and volume?",
            ["Solid", "Liquid", "Gas", "Plasma"],
            0
        ),
        (
            "What property describes how easily a substance burns?",
            ["Flammability", "Density", "Solubility", "Conductivity"],
            0
        ),
    ],
    2: [  # Atomic Forest
        (
            "How many protons does Carbon (C) have?",
            ["6", "12", "8", "4"],
            0
        ),
        (
            "The nucleus contains protons and?",
            ["Neutrons", "Electrons", "Photons", "Quarks"],
            0
        ),
        (
            "Electrons have a ___ charge?",
            ["Negative", "Positive", "Neutral", "Variable"],
            0
        ),
        (
            "The atomic number tells you the number of?",
            ["Protons", "Neutrons", "Electrons", "Isotopes"],
            0
        ),
        (
            "Who proposed the first atomic model?",
            ["John Dalton", "Niels Bohr", "Ernest Rutherford", "J.J. Thomson"],
            0
        ),
        (
            "Isotopes of an element have different numbers of?",
            ["Neutrons", "Protons", "Electrons", "Bonds"],
            0
        ),
        (
            "The mass number equals protons plus?",
            ["Neutrons", "Electrons", "Ions", "Quarks"],
            0
        ),
        (
            "Which subatomic particle has no charge?",
            ["Neutron", "Proton", "Electron", "Photon"],
            0
        ),
    ],
    3: [  # Periodic Plains
        (
            "Elements in the same GROUP have similar?",
            ["Chemical properties", "Atomic masses",
             "Neutron counts", "Physical sizes"],
            0
        ),
        (
            "Sodium (Na) belongs to which group?",
            ["Alkali Metals", "Halogens", "Noble Gases", "Transition Metals"],
            0
        ),
        (
            "Noble gases are unreactive because?",
            ["Full outer electron shells", "They are metals",
             "They have no neutrons", "They are radioactive"],
            0
        ),
        (
            "Atomic radius generally ___ across a period (left to right)?",
            ["Decreases", "Increases", "Stays the same", "Doubles"],
            0
        ),
        (
            "Which is a halogen?",
            ["Chlorine (Cl)", "Calcium (Ca)", "Copper (Cu)", "Cobalt (Co)"],
            0
        ),
        (
            "The periodic table is organized by?",
            ["Atomic number", "Atomic mass", "Alphabetical order",
             "Discovery date"],
            0
        ),
        (
            "Metals are typically found on the ___ of the periodic table?",
            ["Left side", "Right side", "Top row", "Center only"],
            0
        ),
        (
            "Which element has the symbol Fe?",
            ["Iron", "Fluorine", "Francium", "Fermium"],
            0
        ),
    ],
    4: [  # Bond Bay
        (
            "NaCl (table salt) is held together by ___ bonds?",
            ["Ionic", "Covalent", "Metallic", "Hydrogen"],
            0
        ),
        (
            "Covalent bonds involve?",
            ["Sharing electrons", "Transferring electrons",
             "Attracting protons", "Repelling neutrons"],
            0
        ),
        (
            "Ionic bonds form between a ___ and a ___?",
            ["Metal and Nonmetal", "Two metals",
             "Two nonmetals", "Metal and metalloid"],
            0
        ),
        (
            "Water (H2O) has ___ bonds?",
            ["Covalent", "Ionic", "Metallic", "Nuclear"],
            0
        ),
        (
            "Lewis structures show?",
            ["Valence electrons", "All electrons",
             "Only protons", "Nuclear structure"],
            0
        ),
        (
            "An atom that gains electrons becomes a?",
            ["Negative ion/Anion", "Positive ion/Cation",
             "Neutral atom", "Isotope"],
            0
        ),
        (
            "Metallic bonds explain why metals?",
            ["Conduct electricity", "Are transparent",
             "Are gases", "Are magnetic"],
            0
        ),
        (
            "Double bonds share how many electron pairs?",
            ["2", "1", "3", "4"],
            0
        ),
    ],
    5: [  # Reaction Ruins
        (
            "H2 + O2 → H2O is an example of?",
            ["Synthesis reaction", "Decomposition",
             "Single replacement", "Double replacement"],
            0
        ),
        (
            "Balancing equations follows the law of?",
            ["Conservation of Mass", "Conservation of Energy",
             "Gravity", "Thermodynamics"],
            0
        ),
        (
            "A catalyst ___ a chemical reaction?",
            ["Speeds up", "Slows down", "Stops", "Reverses"],
            0
        ),
        (
            "In 2H2O → 2H2 + O2, what type of reaction is this?",
            ["Decomposition", "Synthesis", "Combustion", "Neutralization"],
            0
        ),
        (
            "The substances produced in a chemical reaction are called?",
            ["Products", "Reactants", "Catalysts", "Inhibitors"],
            0
        ),
        (
            "Combustion reactions always produce?",
            ["CO2 and H2O", "Only CO2", "Only H2O", "N2 and O2"],
            0
        ),
        (
            "Which is a sign that a chemical reaction occurred?",
            ["Color change", "Change in container shape",
             "Temperature staying the same", "Mass increasing from nowhere"],
            0
        ),
        (
            "In a single replacement: A + BC → AC + B. What happened?",
            ["A replaced B", "B replaced A", "C was removed", "Nothing changed"],
            0
        ),
    ],
    6: [  # Acid/Base Kingdom
        (
            "What pH is considered acidic?",
            ["Below 7", "Above 7", "Exactly 7", "Above 14"],
            0
        ),
        (
            "HCl (hydrochloric acid) in water releases?",
            ["H+ ions", "OH- ions", "Na+ ions", "Cl2 gas"],
            0
        ),
        (
            "Bases taste ___ and feel ___?",
            ["Bitter and slippery", "Sour and rough",
             "Sweet and dry", "Salty and wet"],
            0
        ),
        (
            "Acid + Base → Salt + ___?",
            ["Water", "Gas", "Metal", "Acid"],
            0
        ),
        (
            "The pH of pure water is?",
            ["7", "0", "14", "5"],
            0
        ),
        (
            "Vinegar is an example of a?",
            ["Weak acid", "Strong acid", "Weak base", "Strong base"],
            0
        ),
        (
            "Litmus paper turns RED in?",
            ["Acid", "Base", "Neutral solution", "Pure water"],
            0
        ),
        (
            "NaOH is classified as?",
            ["A strong base", "A weak base", "A strong acid", "A neutral compound"],
            0
        ),
    ],
}
