import streamlit as st
import time 

# -------------------------------
# 1. PAGE CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="LearnLoop | Your Personal AI Tutor",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="collapsed"
)
# -------------------------------
# 2. LEARNLOOP DESIGN SYSTEM
# -------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #FFFEF9;
    color: #3D4B50;
}

/* Main content spacing */
.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Headings */
h1, h2, h3 {
    color: #526F7D !important;
    font-weight: 700 !important;
}

/* Paragraphs */
p, label {
    color: #526168;
}

/* Buttons */
.stButton > button {
    background-color: #91C9E2;
    color: #263F4A;
    border: none;
    border-radius: 12px;
    padding: 0.65rem 1.2rem;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background-color: #83C9A8;
    color: #263F4A;
    border: none;
}

/* Input fields */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #FFFFFF;
    border-radius: 10px;
}

/* Progress bar */
.stProgress > div > div > div > div {
    background-color: #83C9A8;
}

/* Information and feedback boxes */
.stAlert {
    border-radius: 12px;
}

/* Dividers */
hr {
    border-color: #E8E2D7;
}

/* Remove default top decoration */
header[data-testid="stHeader"] {
    background-color: transparent;
}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# LEARNLOOP SPLASH SCREEN
# -------------------------------

if "splash_seen" not in st.session_state:

    splash = st.empty()

    with splash.container():

        st.markdown("""
        <div style="
            background: linear-gradient(120deg, #E4F4FA, #F9F1DF, #E5F5EC);
            padding: 90px 25px;
            border-radius: 24px;
            text-align: center;
            border: 1px solid #E4E5D9;
            margin-top: 70px;
        ">
            <div style="font-size: 65px;">📘 ✨</div>
            <h1 style="color: #526F7D;">LearnLoop</h1>
            <p style="font-size: 20px; color: #526168;">
                Learn. Practice. Grow.
            </p>
            <p style="color: #71838A;">
                Every concept brings you one step forward.
            </p>
        </div>
        """, unsafe_allow_html=True)

    time.sleep(2)
    st.session_state.splash_seen = True
    st.rerun()

# -------------------------------
# 3. TOPIC DATA
# -------------------------------

topics = {
    "Class 8": {
        "Mathematics": ["Square and Cube Numbers"],
        "Science": ["Journey Inside the Atom"]
    },
    "Class 9": {
        "Mathematics": ["Linear Equations in Two Variables"],
        "Science": ["Motion"]
    },
    "Class 10": {
        "Mathematics": ["Quadratic Equations"],
        "Science": ["Electricity"]
    }
}
# -------------------------------
# LESSON CONTENT
# -------------------------------

lessons = {

    "Square and Cube Numbers": {
        "title": "Understanding Squares and Cubes",
        "introduction": "Learn how numbers can be multiplied by themselves to form squares and cubes.",
        "concepts": [
            {
                "name": "Square Numbers",
                "explanation": "A square number is obtained by multiplying a number by itself. For example, 4 × 4 = 16.",
                "example": "The square of 5 is 5² = 5 × 5 = 25."
            },
            {
                "name": "Cube Numbers",
                "explanation": "A cube number is obtained by multiplying a number by itself three times.",
                "example": "The cube of 3 is 3³ = 3 × 3 × 3 = 27."
            },
            {
                "name": "Perfect Squares",
                "explanation": "A perfect square is a number that can be written as the square of a whole number.",
                "example": "36 is a perfect square because 6 × 6 = 36."
            },
            {
                "name": "Perfect Cubes",
                "explanation": "A perfect cube is a number that can be written as the cube of a whole number.",
                "example": "64 is a perfect cube because 4 × 4 × 4 = 64."
            }
        ],
        "quiz": [
            {"question": "What is 7²?", "options": ["14", "49", "21", "77"], "answer": "49", "explanation": "7² = 7 × 7 = 49.", "concept": "Square Numbers"},
            {"question": "What is 3³?", "options": ["9", "18", "27", "36"], "answer": "27", "explanation": "3³ = 3 × 3 × 3 = 27.", "concept": "Cube Numbers"},
            {"question": "Which is a perfect square?", "options": ["20", "25", "30", "35"], "answer": "25", "explanation": "25 = 5 × 5.", "concept": "Perfect Squares"},
            {"question": "Which is a perfect cube?", "options": ["16", "36", "64", "100"], "answer": "64", "explanation": "64 = 4 × 4 × 4.", "concept": "Perfect Cubes"},
            {"question": "What is the square of 12?", "options": ["24", "124", "144", "122"], "answer": "144", "explanation": "12 × 12 = 144.", "concept": "Square Numbers"}
        ]
    },

    "Journey Inside the Atom": {
        "title": "Journey Inside the Atom",
        "introduction": "Explore the tiny particles that make up matter.",
        "concepts": [
            {
                "name": "What Is an Atom?",
                "explanation": "An atom is the smallest unit of an element that retains its chemical properties. It contains smaller subatomic particles.",
                "example": "A piece of copper contains an enormous number of copper atoms."
            },
            {
                "name": "Protons and Neutrons",
                "explanation": "Protons have a positive charge, while neutrons have no electric charge. Both are found in the nucleus.",
                "example": "A hydrogen-1 atom has one proton and no neutron."
            },
            {
                "name": "Electrons",
                "explanation": "Electrons have a negative charge and occupy regions around the nucleus.",
                "example": "A neutral carbon atom has six electrons."
            },
            {
                "name": "Atomic Number",
                "explanation": "The atomic number is the number of protons in an atom. It identifies the element.",
                "example": "Carbon has atomic number 6 because it has six protons."
            }
        ],
        "quiz": [
            {"question": "Which particle has a positive charge?", "options": ["Electron", "Proton", "Neutron", "Atom"], "answer": "Proton", "explanation": "A proton carries a positive electric charge.", "concept": "Protons and Neutrons"},
            {"question": "Which particle has no electric charge?", "options": ["Proton", "Electron", "Neutron", "Ion"], "answer": "Neutron", "explanation": "A neutron is electrically neutral.", "concept": "Protons and Neutrons"},
            {"question": "Where is the nucleus located?", "options": ["At the centre of an atom", "Outside the atom", "Inside an electron", "There is no nucleus"], "answer": "At the centre of an atom", "explanation": "The nucleus is at the centre of an atom.", "concept": "What Is an Atom?"},
            {"question": "Which particle has a negative charge?", "options": ["Proton", "Neutron", "Electron", "Nucleus"], "answer": "Electron", "explanation": "Electrons carry a negative electric charge.", "concept": "Electrons"},
            {"question": "An atom has 8 protons. What is its atomic number?", "options": ["4", "8", "16", "0"], "answer": "8", "explanation": "Atomic number equals the number of protons.", "concept": "Atomic Number"}
        ]
    },

    "Linear Equations in Two Variables": {
        "title": "Linear Equations in Two Variables",
        "introduction": "Understand equations containing two variables and their solutions.",
        "concepts": [
            {
                "name": "What Is a Linear Equation?",
                "explanation": "A linear equation in two variables can be written as ax + by + c = 0, where a and b are not both zero.",
                "example": "2x + 3y = 6 is a linear equation in two variables."
            },
            {
                "name": "Understanding Variables",
                "explanation": "Variables are symbols, usually x and y, that represent unknown numbers.",
                "example": "In x + y = 10, both x and y are variables."
            },
            {
                "name": "Solutions of an Equation",
                "explanation": "A solution is a pair of values for x and y that makes the equation true.",
                "example": "For x + y = 5, (2, 3) is a solution because 2 + 3 = 5."
            },
            {
                "name": "Graph of a Linear Equation",
                "explanation": "The graph of a linear equation in two variables is a straight line.",
                "example": "The equation y = x has points (0,0), (1,1), and (2,2)."
            }
        ],
        "quiz": [
            {"question": "Which is a linear equation in two variables?", "options": ["x² + y = 5", "2x + 3y = 6", "x³ + y = 2", "xy = 8"], "answer": "2x + 3y = 6", "explanation": "Both variables have power 1 and are not multiplied together.", "concept": "What Is a Linear Equation?"},
            {"question": "In x + y = 9, which are the variables?", "options": ["9 and x", "x and y", "9 and y", "Only x"], "answer": "x and y", "explanation": "x and y represent the unknown values.", "concept": "Understanding Variables"},
            {"question": "Which pair satisfies x + y = 7?", "options": ["(2, 3)", "(3, 4)", "(5, 5)", "(1, 1)"], "answer": "(3, 4)", "explanation": "3 + 4 = 7, so the pair satisfies the equation.", "concept": "Solutions of an Equation"},
            {"question": "What is the graph of a linear equation in two variables?", "options": ["Circle", "Curve", "Straight line", "Triangle"], "answer": "Straight line", "explanation": "A linear equation in two variables represents a straight line.", "concept": "Graph of a Linear Equation"},
            {"question": "Does (2, 1) satisfy 2x + y = 5?", "options": ["Yes", "No", "Only if x = 0", "Cannot be determined"], "answer": "Yes", "explanation": "2(2) + 1 = 5, so the pair is a solution.", "concept": "Solutions of an Equation"}
        ]
    },

    "Motion": {
        "title": "Understanding Motion",
        "introduction": "Motion is the change in position of an object with time relative to a reference point.",
        "concepts": [
            {
                "name": "Distance",
                "explanation": "Distance is the total length of the actual path travelled. It is a scalar quantity.",
                "example": "Walking 5 m forward and 2 m backward gives a total distance of 7 m."
            },
            {
                "name": "Displacement",
                "explanation": "Displacement is the shortest straight-line change from the initial to the final position, including direction.",
                "example": "Walking 5 m forward and 2 m backward gives a displacement of 3 m forward."
            },
            {
                "name": "Speed and Velocity",
                "explanation": "Speed is distance travelled per unit time. Velocity is displacement per unit time and includes direction.",
                "example": "A car covering 100 m in 10 s has an average speed of 10 m/s."
            },
            {
                "name": "Acceleration",
                "explanation": "Acceleration is the rate of change of velocity with time.",
                "example": "If velocity increases from 0 to 10 m/s in 5 s, acceleration is 2 m/s²."
            }
        ],
        "quiz": [
            {"question": "A person walks 5 m forward and 2 m backward. What is the total distance?", "options": ["3 m", "5 m", "7 m", "10 m"], "answer": "7 m", "explanation": "Distance = 5 + 2 = 7 m.", "concept": "Distance"},
            {"question": "A person walks 5 m forward and 2 m backward. What is the displacement?", "options": ["7 m forward", "3 m forward", "3 m backward", "5 m forward"], "answer": "3 m forward", "explanation": "Displacement = 5 - 2 = 3 m forward.", "concept": "Displacement"},
            {"question": "A car travels 120 metres in 10 seconds. What is its speed?", "options": ["10 m/s", "12 m/s", "20 m/s", "1200 m/s"], "answer": "12 m/s", "explanation": "Speed = 120 / 10 = 12 m/s.", "concept": "Speed and Velocity"},
            {"question": "A student moves 40 metres east in 8 seconds. What is the average velocity?", "options": ["5 m/s east", "8 m/s east", "32 m/s east", "5 m/s west"], "answer": "5 m/s east", "explanation": "Velocity = displacement / time = 40 / 8 = 5 m/s east.", "concept": "Speed and Velocity"},
            {"question": "Velocity increases from 0 m/s to 20 m/s in 5 seconds. What is the acceleration?", "options": ["2 m/s²", "4 m/s²", "5 m/s²", "10 m/s²"], "answer": "4 m/s²", "explanation": "Acceleration = (20 - 0) / 5 = 4 m/s².", "concept": "Acceleration"}
        ]
    },

    "Algebraic Identities": {
        "title": "Exploring Algebraic Identities",
        "introduction": "Learn useful algebraic patterns that make expressions easier to expand and simplify.",
        "concepts": [
            {
                "name": "Square of a Sum",
                "explanation": "The identity is (a + b)² = a² + 2ab + b².",
                "example": "(x + 3)² = x² + 6x + 9."
            },
            {
                "name": "Square of a Difference",
                "explanation": "The identity is (a - b)² = a² - 2ab + b².",
                "example": "(x - 4)² = x² - 8x + 16."
            },
            {
                "name": "Difference of Two Squares",
                "explanation": "The identity is (a + b)(a - b) = a² - b².",
                "example": "(x + 5)(x - 5) = x² - 25."
            },
            {
                "name": "Using Identities",
                "explanation": "Identities help expand and simplify algebraic expressions without multiplying every term separately.",
                "example": "Using (a + b)², 12² = (10 + 2)² = 100 + 40 + 4 = 144."
            }
        ],
        "quiz": [
            {"question": "What is (a + b)²?", "options": ["a² + b²", "a² + 2ab + b²", "a² - 2ab + b²", "2a + 2b"], "answer": "a² + 2ab + b²", "explanation": "The square of a sum includes the middle term 2ab.", "concept": "Square of a Sum"},
            {"question": "Expand (x + 2)².", "options": ["x² + 4", "x² + 2x + 4", "x² + 4x + 4", "x² - 4x + 4"], "answer": "x² + 4x + 4", "explanation": "x² + 2(x)(2) + 2² = x² + 4x + 4.", "concept": "Square of a Sum"},
            {"question": "What is (a - b)²?", "options": ["a² - b²", "a² + 2ab + b²", "a² - 2ab + b²", "a² + b²"], "answer": "a² - 2ab + b²", "explanation": "The square of a difference has a negative middle term.", "concept": "Square of a Difference"},
            {"question": "Simplify (x + 3)(x - 3).", "options": ["x² + 9", "x² - 9", "x² - 6x + 9", "x² + 6x + 9"], "answer": "x² - 9", "explanation": "Using (a+b)(a-b) = a²-b².", "concept": "Difference of Two Squares"},
            {"question": "Using an identity, what is 21²?", "options": ["421", "441", "461", "401"], "answer": "441", "explanation": "(20 + 1)² = 400 + 40 + 1 = 441.", "concept": "Using Identities"}
        ]
    },

    "Quadratic Equations": {
        "title": "Understanding Quadratic Equations",
        "introduction": "Explore equations in which the highest power of the variable is two.",
        "concepts": [
            {
                "name": "What Is a Quadratic Equation?",
                "explanation": "A quadratic equation has the standard form ax² + bx + c = 0, where a is not zero.",
                "example": "x² + 5x + 6 = 0 is a quadratic equation."
            },
            {
                "name": "Standard Form",
                "explanation": "In ax² + bx + c = 0, a is the coefficient of x², b is the coefficient of x, and c is the constant.",
                "example": "In 2x² + 3x - 5 = 0, a = 2, b = 3, c = -5."
            },
            {
                "name": "Factorisation",
                "explanation": "Factorisation rewrites a quadratic expression as a product of simpler expressions.",
                "example": "x² + 5x + 6 = (x + 2)(x + 3)."
            },
            {
                "name": "Roots of an Equation",
                "explanation": "Roots are the values of the variable that make the quadratic equation equal to zero.",
                "example": "For (x - 2)(x - 3) = 0, the roots are 2 and 3."
            }
        ],
        "quiz": [
            {"question": "Which is a quadratic equation?", "options": ["2x + 3 = 0", "x² + 3x + 2 = 0", "x³ + 1 = 0", "x + y = 5"], "answer": "x² + 3x + 2 = 0", "explanation": "The highest power of x is 2.", "concept": "What Is a Quadratic Equation?"},
            {"question": "In 3x² + 4x + 5 = 0, what is a?", "options": ["3", "4", "5", "0"], "answer": "3", "explanation": "The coefficient of x² is a.", "concept": "Standard Form"},
            {"question": "Factorise x² + 5x + 6.", "options": ["(x + 1)(x + 6)", "(x + 2)(x + 3)", "(x - 2)(x - 3)", "(x + 5)(x + 1)"], "answer": "(x + 2)(x + 3)", "explanation": "2 × 3 = 6 and 2 + 3 = 5.", "concept": "Factorisation"},
            {"question": "What are the roots of (x - 4)(x - 2) = 0?", "options": ["4 and 2", "4 and -2", "-4 and 2", "Only 6"], "answer": "4 and 2", "explanation": "Each factor is zero when x = 4 or x = 2.", "concept": "Roots of an Equation"},
            {"question": "What is the value of x if x² - 9 = 0 and x is positive?", "options": ["-9", "0", "3", "9"], "answer": "3", "explanation": "x² = 9, so the positive root is 3.", "concept": "Roots of an Equation"}
        ]
    },

    "Electricity": {
        "title": "Understanding Electricity",
        "introduction": "Learn about electric current, potential difference, resistance, and circuits.",
        "concepts": [
            {
                "name": "Electric Current",
                "explanation": "Electric current is the rate of flow of electric charge. Its SI unit is ampere (A).",
                "example": "A current of 2 A means 2 coulombs of charge flow each second."
            },
            {
                "name": "Potential Difference",
                "explanation": "Potential difference is the work done per unit charge to move charge between two points. Its unit is volt (V).",
                "example": "A 6 V battery provides a potential difference of 6 volts."
            },
            {
                "name": "Resistance",
                "explanation": "Resistance is the opposition offered by a conductor to the flow of electric current. Its unit is ohm (Ω).",
                "example": "A resistor of 4 Ω opposes the flow of current."
            },
            {
                "name": "Ohm's Law",
                "explanation": "At constant temperature, the potential difference across a conductor is directly proportional to the current through it: V = IR.",
                "example": "If I = 2 A and R = 3 Ω, then V = 2 × 3 = 6 V."
            }
        ],
        "quiz": [
            {"question": "What is the SI unit of electric current?", "options": ["Volt", "Ohm", "Ampere", "Watt"], "answer": "Ampere", "explanation": "Electric current is measured in amperes (A).", "concept": "Electric Current"},
            {"question": "What is the SI unit of potential difference?", "options": ["Volt", "Ampere", "Ohm", "Coulomb"], "answer": "Volt", "explanation": "Potential difference is measured in volts (V).", "concept": "Potential Difference"},
            {"question": "What is the SI unit of resistance?", "options": ["Watt", "Ohm", "Volt", "Ampere"], "answer": "Ohm", "explanation": "Resistance is measured in ohms (Ω).", "concept": "Resistance"},
            {"question": "Which formula represents Ohm's law?", "options": ["V = IR", "V = I/R", "I = VR", "R = VI"], "answer": "V = IR", "explanation": "Ohm's law states V = IR.", "concept": "Ohm's Law"},
            {"question": "A 4 Ω resistor carries 2 A current. What is the potential difference?", "options": ["2 V", "4 V", "6 V", "8 V"], "answer": "8 V", "explanation": "V = IR = 2 × 4 = 8 V.", "concept": "Ohm's Law"}
        ]
    },

    "Life Processes": {
        "title": "Understanding Life Processes",
        "introduction": "Discover the basic processes that living organisms need to stay alive.",
        "concepts": [
            {
                "name": "Nutrition",
                "explanation": "Nutrition is the process by which organisms obtain food and use it for energy, growth, and repair.",
                "example": "Green plants prepare food through photosynthesis."
            },
            {
                "name": "Respiration",
                "explanation": "Respiration is the process of breaking down food to release usable energy.",
                "example": "Cells release energy from glucose during cellular respiration."
            },
            {
                "name": "Transportation",
                "explanation": "Transportation moves materials such as nutrients, gases, and water around an organism.",
                "example": "Blood transports oxygen and nutrients in humans."
            },
            {
                "name": "Excretion",
                "explanation": "Excretion is the removal of metabolic waste products from the body.",
                "example": "Human kidneys filter blood and help remove wastes through urine."
            }
        ],
        "quiz": [
            {"question": "Which process helps organisms obtain food?", "options": ["Excretion", "Nutrition", "Transportation", "Respiration"], "answer": "Nutrition", "explanation": "Nutrition provides food and nutrients needed by organisms.", "concept": "Nutrition"},
            {"question": "Which process releases energy from food?", "options": ["Respiration", "Excretion", "Transportation", "Growth"], "answer": "Respiration", "explanation": "Respiration releases usable energy from food.", "concept": "Respiration"},
            {"question": "Which component transports oxygen in human blood?", "options": ["Platelets", "Haemoglobin", "Plasma only", "Saliva"], "answer": "Haemoglobin", "explanation": "Haemoglobin in red blood cells carries oxygen.", "concept": "Transportation"},
            {"question": "Which organs filter blood to remove wastes in humans?", "options": ["Lungs", "Kidneys", "Stomach", "Heart"], "answer": "Kidneys", "explanation": "Kidneys filter blood and help form urine.", "concept": "Excretion"},
            {"question": "Which process removes metabolic wastes from the body?", "options": ["Nutrition", "Respiration", "Excretion", "Photosynthesis"], "answer": "Excretion", "explanation": "Excretion removes metabolic waste products.", "concept": "Excretion"}
        ]
    }
}
hindi_lessons = {
    "Square and Cube Numbers": {
        "title": "वर्ग और घन संख्याओं को समझें",
        "introduction": "जानें कि किसी संख्या को स्वयं से गुणा करने पर वर्ग और घन कैसे बनते हैं।",
        "concepts": [
            {
                "name": "वर्ग संख्याएँ (Square Numbers)",
                "explanation": "किसी संख्या को उसी संख्या से गुणा करने पर वर्ग संख्या प्राप्त होती है। उदाहरण: 4 × 4 = 16।",
                "example": "5 का वर्ग: 5² = 5 × 5 = 25।"
            },
            {
                "name": "घन संख्याएँ (Cube Numbers)",
                "explanation": "किसी संख्या को तीन बार आपस में गुणा करने पर घन संख्या प्राप्त होती है।",
                "example": "3 का घन: 3³ = 3 × 3 × 3 = 27।"
            },
            {
                "name": "पूर्ण वर्ग (Perfect Squares)",
                "explanation": "ऐसी संख्या जिसे किसी पूर्ण संख्या के वर्ग के रूप में लिखा जा सके, पूर्ण वर्ग कहलाती है।",
                "example": "36 एक पूर्ण वर्ग है क्योंकि 6 × 6 = 36।"
            },
            {
                "name": "पूर्ण घन (Perfect Cubes)",
                "explanation": "ऐसी संख्या जिसे किसी पूर्ण संख्या के घन के रूप में लिखा जा सके, पूर्ण घन कहलाती है।",
                "example": "64 एक पूर्ण घन है क्योंकि 4 × 4 × 4 = 64।"
            }
        ]
    },

    "Journey Inside the Atom": {
        "title": "परमाणु के अंदर की यात्रा",
        "introduction": "पदार्थ बनाने वाले बहुत छोटे कणों के बारे में जानें।",
        "concepts": [
            {
                "name": "परमाणु क्या है? (Atom)",
                "explanation": "परमाणु किसी तत्व की सबसे छोटी इकाई है जो उसके रासायनिक गुणों को बनाए रखती है। इसमें और भी छोटे कण होते हैं।",
                "example": "ताँबे के एक छोटे टुकड़े में बहुत बड़ी संख्या में ताँबे के परमाणु होते हैं।"
            },
            {
                "name": "प्रोटॉन और न्यूट्रॉन (Protons and Neutrons)",
                "explanation": "प्रोटॉन पर धनात्मक आवेश (Positive Charge) होता है, जबकि न्यूट्रॉन पर कोई विद्युत आवेश नहीं होता। दोनों परमाणु के नाभिक (Nucleus) में पाए जाते हैं।",
                "example": "हाइड्रोजन-1 के परमाणु में एक प्रोटॉन और कोई न्यूट्रॉन नहीं होता।"
            },
            {
                "name": "इलेक्ट्रॉन (Electrons)",
                "explanation": "इलेक्ट्रॉन पर ऋणात्मक आवेश (Negative Charge) होता है और वे नाभिक के आसपास के क्षेत्रों में पाए जाते हैं।",
                "example": "एक उदासीन कार्बन परमाणु में छह इलेक्ट्रॉन होते हैं।"
            },
            {
                "name": "परमाणु क्रमांक (Atomic Number)",
                "explanation": "परमाणु में प्रोटॉनों की संख्या को परमाणु क्रमांक कहते हैं। इससे तत्व की पहचान होती है।",
                "example": "कार्बन का परमाणु क्रमांक 6 है क्योंकि इसमें छह प्रोटॉन होते हैं।"
            }
        ]
    },

    "Linear Equations in Two Variables": {
        "title": "दो चरों वाले रैखिक समीकरण",
        "introduction": "दो चर वाले समीकरणों और उनके हल को समझें।",
        "concepts": [
            {
                "name": "रैखिक समीकरण क्या है? (Linear Equation)",
                "explanation": "दो चर वाला रैखिक समीकरण ax + by + c = 0 के रूप में लिखा जा सकता है, जहाँ a और b दोनों एक साथ शून्य नहीं होते।",
                "example": "2x + 3y = 6 दो चर वाला एक रैखिक समीकरण है।"
            },
            {
                "name": "चर को समझना (Variables)",
                "explanation": "चर ऐसे प्रतीक होते हैं, जैसे x और y, जो अज्ञात संख्याओं को दर्शाते हैं।",
                "example": "x + y = 10 में x और y दोनों चर हैं।"
            },
            {
                "name": "समीकरण के हल (Solutions)",
                "explanation": "x और y के ऐसे दो मानों के जोड़े को हल कहते हैं जिन्हें रखने पर समीकरण सही हो जाता है।",
                "example": "x + y = 5 में (2, 3) एक हल है क्योंकि 2 + 3 = 5।"
            },
            {
                "name": "रैखिक समीकरण का आलेख (Graph)",
                "explanation": "दो चर वाले रैखिक समीकरण का आलेख एक सीधी रेखा होता है।",
                "example": "y = x के कुछ बिंदु (0,0), (1,1) और (2,2) हैं।"
            }
        ]
    },

    "Motion": {
        "title": "गति को समझें (Motion)",
        "introduction": "किसी वस्तु की स्थिति में समय के साथ होने वाला बदलाव, किसी संदर्भ बिंदु के अनुसार, गति कहलाता है।",
        "concepts": [
            {
                "name": "दूरी (Distance)",
                "explanation": "किसी वस्तु द्वारा तय किए गए वास्तविक रास्ते की कुल लंबाई दूरी कहलाती है। यह एक अदिश राशि (Scalar Quantity) है।",
                "example": "5 मीटर आगे और 2 मीटर पीछे चलने पर कुल दूरी 7 मीटर होगी।"
            },
            {
                "name": "विस्थापन (Displacement)",
                "explanation": "प्रारंभिक स्थिति से अंतिम स्थिति तक की सबसे छोटी सीधी दूरी, दिशा सहित, विस्थापन कहलाती है।",
                "example": "5 मीटर आगे और 2 मीटर पीछे चलने पर विस्थापन 3 मीटर आगे होगा।"
            },
            {
                "name": "चाल और वेग (Speed and Velocity)",
                "explanation": "प्रति इकाई समय में तय की गई दूरी चाल कहलाती है। प्रति इकाई समय में विस्थापन वेग कहलाता है और इसमें दिशा भी शामिल होती है।",
                "example": "एक कार 10 सेकंड में 100 मीटर चलती है, तो उसकी औसत चाल 10 m/s होगी।"
            },
            {
                "name": "त्वरण (Acceleration)",
                "explanation": "समय के साथ वेग में होने वाले परिवर्तन की दर को त्वरण कहते हैं।",
                "example": "यदि वेग 5 सेकंड में 0 से 10 m/s हो जाता है, तो त्वरण 2 m/s² होगा।"
            }
        ]
    }
    ,

    "Algebraic Identities": {
        "title": "बीजीय सर्वसमिकाएँ (Algebraic Identities)",
        "introduction": "ऐसे उपयोगी बीजीय सूत्र सीखें जिनसे व्यंजकों को आसानी से हल और सरल किया जा सकता है।",
        "concepts": [
            {
                "name": "योग का वर्ग (Square of a Sum)",
                "explanation": "इसका सूत्र है: (a + b)² = a² + 2ab + b²।",
                "example": "(x + 3)² = x² + 6x + 9।"
            },
            {
                "name": "अंतर का वर्ग (Square of a Difference)",
                "explanation": "इसका सूत्र है: (a - b)² = a² - 2ab + b²।",
                "example": "(x - 4)² = x² - 8x + 16।"
            },
            {
                "name": "दो वर्गों का अंतर (Difference of Two Squares)",
                "explanation": "इसका सूत्र है: (a + b)(a - b) = a² - b²।",
                "example": "(x + 5)(x - 5) = x² - 25।"
            },
            {
                "name": "सर्वसमिकाओं का उपयोग (Using Identities)",
                "explanation": "सर्वसमिकाओं की मदद से हर पद को अलग-अलग गुणा किए बिना व्यंजकों को सरल बनाया जा सकता है।",
                "example": "(10 + 2)² = 100 + 40 + 4 = 144। इसलिए 12² = 144।"
            }
        ]
    },

    "Quadratic Equations": {
        "title": "द्विघात समीकरण (Quadratic Equations)",
        "introduction": "ऐसे समीकरणों को समझें जिनमें चर की सबसे बड़ी घात दो होती है।",
        "concepts": [
            {
                "name": "द्विघात समीकरण क्या है?",
                "explanation": "द्विघात समीकरण का मानक रूप ax² + bx + c = 0 होता है, जहाँ a शून्य नहीं होता।",
                "example": "x² + 5x + 6 = 0 एक द्विघात समीकरण है।"
            },
            {
                "name": "मानक रूप (Standard Form)",
                "explanation": "ax² + bx + c = 0 में a, x² का गुणांक है, b, x का गुणांक है और c अचर पद है।",
                "example": "2x² + 3x - 5 = 0 में a = 2, b = 3 और c = -5।"
            },
            {
                "name": "गुणनखंड विधि (Factorisation)",
                "explanation": "गुणनखंड विधि में किसी द्विघात व्यंजक को सरल व्यंजकों के गुणनफल के रूप में लिखा जाता है।",
                "example": "x² + 5x + 6 = (x + 2)(x + 3)।"
            },
            {
                "name": "समीकरण के मूल (Roots)",
                "explanation": "चर के वे मान जिनसे द्विघात समीकरण का मान शून्य हो जाता है, उसके मूल कहलाते हैं।",
                "example": "(x - 2)(x - 3) = 0 के मूल 2 और 3 हैं।"
            }
        ]
    },

    "Electricity": {
        "title": "विद्युत को समझें (Electricity)",
        "introduction": "विद्युत धारा, विभवांतर, प्रतिरोध और विद्युत परिपथ के बारे में जानें।",
        "concepts": [
            {
                "name": "विद्युत धारा (Electric Current)",
                "explanation": "विद्युत आवेश के प्रवाह की दर को विद्युत धारा कहते हैं। इसकी SI इकाई एम्पियर (A) है।",
                "example": "2 A धारा का अर्थ है कि प्रत्येक सेकंड में 2 कूलॉम आवेश प्रवाहित होता है।"
            },
            {
                "name": "विभवांतर (Potential Difference)",
                "explanation": "दो बिंदुओं के बीच प्रति इकाई आवेश को ले जाने में किए गए कार्य को विभवांतर कहते हैं। इसकी इकाई वोल्ट (V) है।",
                "example": "6 V की बैटरी 6 वोल्ट का विभवांतर प्रदान करती है।"
            },
            {
                "name": "प्रतिरोध (Resistance)",
                "explanation": "विद्युत धारा के प्रवाह में किसी चालक द्वारा उत्पन्न रुकावट को प्रतिरोध कहते हैं। इसकी इकाई ओम (Ω) है।",
                "example": "4 Ω का प्रतिरोधक विद्युत धारा के प्रवाह का विरोध करता है।"
            },
            {
                "name": "ओम का नियम (Ohm's Law)",
                "explanation": "स्थिर तापमान पर किसी चालक के सिरों के बीच विभवांतर, उसमें प्रवाहित धारा के समानुपाती होता है। सूत्र: V = IR।",
                "example": "यदि I = 2 A और R = 3 Ω है, तो V = 2 × 3 = 6 V।"
            }
        ]
    },

    "Life Processes": {
        "title": "जीवन प्रक्रियाओं को समझें (Life Processes)",
        "introduction": "जीवों के जीवित रहने के लिए आवश्यक बुनियादी प्रक्रियाओं के बारे में जानें।",
        "concepts": [
            {
                "name": "पोषण (Nutrition)",
                "explanation": "भोजन प्राप्त करने और उसका उपयोग ऊर्जा, वृद्धि तथा शरीर की मरम्मत के लिए करने की प्रक्रिया को पोषण कहते हैं।",
                "example": "हरे पौधे प्रकाश संश्लेषण (Photosynthesis) द्वारा अपना भोजन बनाते हैं।"
            },
            {
                "name": "श्वसन (Respiration)",
                "explanation": "भोजन को तोड़कर उपयोगी ऊर्जा प्राप्त करने की प्रक्रिया श्वसन कहलाती है।",
                "example": "कोशिकीय श्वसन (Cellular Respiration) के दौरान कोशिकाएँ ग्लूकोज़ से ऊर्जा प्राप्त करती हैं।"
            },
            {
                "name": "परिवहन (Transportation)",
                "explanation": "जीव के शरीर में पोषक तत्वों, गैसों और पानी जैसे पदार्थों को एक स्थान से दूसरे स्थान तक पहुँचाने की प्रक्रिया परिवहन कहलाती है।",
                "example": "मनुष्य के शरीर में रक्त ऑक्सीजन और पोषक तत्वों को पहुँचाता है।"
            },
            {
                "name": "उत्सर्जन (Excretion)",
                "explanation": "शरीर से उपापचयी अपशिष्ट पदार्थों (Metabolic Wastes) को बाहर निकालने की प्रक्रिया उत्सर्जन कहलाती है।",
                "example": "मनुष्य की किडनी रक्त को छानकर मूत्र के माध्यम से अपशिष्ट पदार्थ बाहर निकालने में मदद करती है।"
            }
        ]
    }
    }
hindi_quiz = {

    "Square and Cube Numbers": [
        {"question": "7² का मान क्या है?", "options": ["14", "49", "21", "77"], "answer": "49", "explanation": "7² = 7 × 7 = 49।", "concept": "Square Numbers"},
        {"question": "3³ का मान क्या है?", "options": ["9", "18", "27", "36"], "answer": "27", "explanation": "3³ = 3 × 3 × 3 = 27।", "concept": "Cube Numbers"},
        {"question": "इनमें से कौन-सी पूर्ण वर्ग संख्या है?", "options": ["20", "25", "30", "35"], "answer": "25", "explanation": "25 = 5 × 5।", "concept": "Perfect Squares"},
        {"question": "इनमें से कौन-सी पूर्ण घन संख्या है?", "options": ["16", "36", "64", "100"], "answer": "64", "explanation": "64 = 4 × 4 × 4।", "concept": "Perfect Cubes"},
        {"question": "12 का वर्ग कितना है?", "options": ["24", "124", "144", "122"], "answer": "144", "explanation": "12 × 12 = 144।", "concept": "Square Numbers"}
    ],

    "Journey Inside the Atom": [
        {"question": "किस कण पर धनात्मक आवेश होता है?", "options": ["इलेक्ट्रॉन", "प्रोटॉन", "न्यूट्रॉन", "परमाणु"], "answer": "प्रोटॉन", "explanation": "प्रोटॉन पर धनात्मक विद्युत आवेश होता है।", "concept": "Protons and Neutrons"},
        {"question": "किस कण पर कोई विद्युत आवेश नहीं होता?", "options": ["प्रोटॉन", "इलेक्ट्रॉन", "न्यूट्रॉन", "आयन"], "answer": "न्यूट्रॉन", "explanation": "न्यूट्रॉन विद्युत रूप से उदासीन होता है।", "concept": "Protons and Neutrons"},
        {"question": "परमाणु का नाभिक कहाँ होता है?", "options": ["परमाणु के केंद्र में", "परमाणु के बाहर", "इलेक्ट्रॉन के अंदर", "परमाणु में नाभिक नहीं होता"], "answer": "परमाणु के केंद्र में", "explanation": "नाभिक परमाणु के केंद्र में स्थित होता है।", "concept": "What Is an Atom?"},
        {"question": "किस कण पर ऋणात्मक आवेश होता है?", "options": ["प्रोटॉन", "न्यूट्रॉन", "इलेक्ट्रॉन", "नाभिक"], "answer": "इलेक्ट्रॉन", "explanation": "इलेक्ट्रॉन पर ऋणात्मक विद्युत आवेश होता है।", "concept": "Electrons"},
        {"question": "एक परमाणु में 8 प्रोटॉन हैं। उसका परमाणु क्रमांक क्या होगा?", "options": ["4", "8", "16", "0"], "answer": "8", "explanation": "परमाणु क्रमांक = प्रोटॉनों की संख्या।", "concept": "Atomic Number"}
    ],

    "Linear Equations in Two Variables": [
        {"question": "इनमें से कौन-सा दो चर वाला रैखिक समीकरण है?", "options": ["x² + y = 5", "2x + 3y = 6", "x³ + y = 2", "xy = 8"], "answer": "2x + 3y = 6", "explanation": "इसमें दोनों चरों की घात 1 है और वे आपस में गुणा नहीं हो रहे हैं।", "concept": "What Is a Linear Equation?"},
        {"question": "x + y = 9 में चर कौन-से हैं?", "options": ["9 और x", "x और y", "9 और y", "केवल x"], "answer": "x और y", "explanation": "x और y अज्ञात मानों को दर्शाते हैं।", "concept": "Understanding Variables"},
        {"question": "कौन-सा जोड़ा x + y = 7 को संतुष्ट करता है?", "options": ["(2, 3)", "(3, 4)", "(5, 5)", "(1, 1)"], "answer": "(3, 4)", "explanation": "3 + 4 = 7, इसलिए यह समीकरण का हल है।", "concept": "Solutions of an Equation"},
        {"question": "दो चर वाले रैखिक समीकरण का आलेख कैसा होता है?", "options": ["वृत्त", "वक्र रेखा", "सीधी रेखा", "त्रिभुज"], "answer": "सीधी रेखा", "explanation": "दो चर वाला रैखिक समीकरण एक सीधी रेखा दर्शाता है।", "concept": "Graph of a Linear Equation"},
        {"question": "क्या (2, 1), 2x + y = 5 को संतुष्ट करता है?", "options": ["हाँ", "नहीं", "केवल जब x = 0", "निर्धारित नहीं किया जा सकता"], "answer": "हाँ", "explanation": "2(2) + 1 = 5, इसलिए यह एक हल है।", "concept": "Solutions of an Equation"}
    ],

    "Motion": [
        {"question": "एक व्यक्ति 5 मीटर आगे और 2 मीटर पीछे चलता है। कुल दूरी कितनी है?", "options": ["3 m", "5 m", "7 m", "10 m"], "answer": "7 m", "explanation": "दूरी = 5 + 2 = 7 m।", "concept": "Distance"},
        {"question": "एक व्यक्ति 5 मीटर आगे और 2 मीटर पीछे चलता है। उसका विस्थापन कितना है?", "options": ["7 m आगे", "3 m आगे", "3 m पीछे", "5 m आगे"], "answer": "3 m आगे", "explanation": "विस्थापन = 5 - 2 = 3 m आगे।", "concept": "Displacement"},
        {"question": "एक कार 10 सेकंड में 120 मीटर चलती है। उसकी चाल कितनी है?", "options": ["10 m/s", "12 m/s", "20 m/s", "1200 m/s"], "answer": "12 m/s", "explanation": "चाल = 120 / 10 = 12 m/s।", "concept": "Speed and Velocity"},
        {"question": "एक विद्यार्थी 8 सेकंड में पूर्व दिशा में 40 मीटर चलता है। उसका औसत वेग कितना है?", "options": ["5 m/s पूर्व", "8 m/s पूर्व", "32 m/s पूर्व", "5 m/s पश्चिम"], "answer": "5 m/s पूर्व", "explanation": "वेग = विस्थापन / समय = 40 / 8 = 5 m/s पूर्व।", "concept": "Speed and Velocity"},
        {"question": "वेग 5 सेकंड में 0 m/s से 20 m/s हो जाता है। त्वरण कितना है?", "options": ["2 m/s²", "4 m/s²", "5 m/s²", "10 m/s²"], "answer": "4 m/s²", "explanation": "त्वरण = (20 - 0) / 5 = 4 m/s²।", "concept": "Acceleration"}
    ],

    "Algebraic Identities": [
        {"question": "(a + b)² का सही सूत्र कौन-सा है?", "options": ["a² + b²", "a² + 2ab + b²", "a² - 2ab + b²", "2a + 2b"], "answer": "a² + 2ab + b²", "explanation": "योग के वर्ग में बीच का पद 2ab होता है।", "concept": "Square of a Sum"},
        {"question": "(x + 2)² को फैलाने पर क्या मिलेगा?", "options": ["x² + 4", "x² + 2x + 4", "x² + 4x + 4", "x² - 4x + 4"], "answer": "x² + 4x + 4", "explanation": "x² + 2(x)(2) + 2² = x² + 4x + 4।", "concept": "Square of a Sum"},
        {"question": "(a - b)² का सही सूत्र कौन-सा है?", "options": ["a² - b²", "a² + 2ab + b²", "a² - 2ab + b²", "a² + b²"], "answer": "a² - 2ab + b²", "explanation": "अंतर के वर्ग में बीच का पद -2ab होता है।", "concept": "Square of a Difference"},
        {"question": "(x + 3)(x - 3) को सरल करें।", "options": ["x² + 9", "x² - 9", "x² - 6x + 9", "x² + 6x + 9"], "answer": "x² - 9", "explanation": "(a+b)(a-b) = a²-b² का उपयोग करें।", "concept": "Difference of Two Squares"},
        {"question": "सर्वसमिका का उपयोग करके 21² का मान निकालें।", "options": ["421", "441", "461", "401"], "answer": "441", "explanation": "(20 + 1)² = 400 + 40 + 1 = 441।", "concept": "Using Identities"}
    ],

    "Quadratic Equations": [
        {"question": "इनमें से कौन-सा द्विघात समीकरण है?", "options": ["2x + 3 = 0", "x² + 3x + 2 = 0", "x³ + 1 = 0", "x + y = 5"], "answer": "x² + 3x + 2 = 0", "explanation": "इस समीकरण में x की सबसे बड़ी घात 2 है।", "concept": "What Is a Quadratic Equation?"},
        {"question": "3x² + 4x + 5 = 0 में a का मान क्या है?", "options": ["3", "4", "5", "0"], "answer": "3", "explanation": "x² का गुणांक a होता है।", "concept": "Standard Form"},
        {"question": "x² + 5x + 6 का गुणनखंड करें।", "options": ["(x + 1)(x + 6)", "(x + 2)(x + 3)", "(x - 2)(x - 3)", "(x + 5)(x + 1)"], "answer": "(x + 2)(x + 3)", "explanation": "2 × 3 = 6 और 2 + 3 = 5।", "concept": "Factorisation"},
        {"question": "(x - 4)(x - 2) = 0 के मूल क्या हैं?", "options": ["4 और 2", "4 और -2", "-4 और 2", "केवल 6"], "answer": "4 और 2", "explanation": "जब x = 4 या x = 2 होगा, तब गुणनखंड शून्य होगा।", "concept": "Roots of an Equation"},
        {"question": "यदि x² - 9 = 0 और x धनात्मक है, तो x का मान क्या होगा?", "options": ["-9", "0", "3", "9"], "answer": "3", "explanation": "x² = 9, इसलिए धनात्मक मूल 3 है।", "concept": "Roots of an Equation"}
    ],

    "Electricity": [
        {"question": "विद्युत धारा की SI इकाई क्या है?", "options": ["वोल्ट", "ओम", "एम्पियर", "वाट"], "answer": "एम्पियर", "explanation": "विद्युत धारा को एम्पियर (A) में मापा जाता है।", "concept": "Electric Current"},
        {"question": "विभवांतर की SI इकाई क्या है?", "options": ["वोल्ट", "एम्पियर", "ओम", "कूलॉम"], "answer": "वोल्ट", "explanation": "विभवांतर को वोल्ट (V) में मापा जाता है।", "concept": "Potential Difference"},
        {"question": "प्रतिरोध की SI इकाई क्या है?", "options": ["वाट", "ओम", "वोल्ट", "एम्पियर"], "answer": "ओम", "explanation": "प्रतिरोध को ओम (Ω) में मापा जाता है।", "concept": "Resistance"},
        {"question": "ओम के नियम का सही सूत्र कौन-सा है?", "options": ["V = IR", "V = I/R", "I = VR", "R = VI"], "answer": "V = IR", "explanation": "ओम का नियम बताता है कि V = IR।", "concept": "Ohm's Law"},
        {"question": "4 Ω के प्रतिरोधक में 2 A धारा बहती है। विभवांतर कितना होगा?", "options": ["2 V", "4 V", "6 V", "8 V"], "answer": "8 V", "explanation": "V = IR = 2 × 4 = 8 V।", "concept": "Ohm's Law"}
    ],

    "Life Processes": [
        {"question": "जीवों को भोजन प्राप्त करने में कौन-सी प्रक्रिया मदद करती है?", "options": ["उत्सर्जन", "पोषण", "परिवहन", "श्वसन"], "answer": "पोषण", "explanation": "पोषण से जीवों को भोजन और आवश्यक पोषक तत्व मिलते हैं।", "concept": "Nutrition"},
        {"question": "भोजन से ऊर्जा किस प्रक्रिया द्वारा प्राप्त होती है?", "options": ["श्वसन", "उत्सर्जन", "परिवहन", "वृद्धि"], "answer": "श्वसन", "explanation": "श्वसन भोजन से उपयोगी ऊर्जा मुक्त करता है।", "concept": "Respiration"},
        {"question": "मनुष्य के रक्त में ऑक्सीजन कौन-सा घटक पहुँचाता है?", "options": ["प्लेटलेट्स", "हीमोग्लोबिन", "केवल प्लाज़्मा", "लार"], "answer": "हीमोग्लोबिन", "explanation": "लाल रक्त कोशिकाओं में मौजूद हीमोग्लोबिन ऑक्सीजन ले जाता है।", "concept": "Transportation"},
        {"question": "मनुष्य में रक्त को छानकर अपशिष्ट पदार्थ हटाने वाले अंग कौन-से हैं?", "options": ["फेफड़े", "गुर्दे (Kidneys)", "पेट", "हृदय"], "answer": "गुर्दे (Kidneys)", "explanation": "गुर्दे रक्त को छानते हैं और मूत्र बनाने में मदद करते हैं।", "concept": "Excretion"},
        {"question": "शरीर से उपापचयी अपशिष्ट पदार्थ किस प्रक्रिया द्वारा बाहर निकाले जाते हैं?", "options": ["पोषण", "श्वसन", "उत्सर्जन", "प्रकाश संश्लेषण"], "answer": "उत्सर्जन", "explanation": "उत्सर्जन शरीर से उपापचयी अपशिष्ट पदार्थों को हटाता है।", "concept": "Excretion"}
    ]
  }
# -------------------------------
# 3. SESSION STATE
# -------------------------------

if "page" not in st.session_state:
    st.session_state.page = "home"

if "language" not in st.session_state:
    st.session_state.language = "English"

# -------------------------------
# 4. COMMON FUNCTIONS
# -------------------------------

def show_title(title, subtitle):
    st.title(title)
    st.caption(subtitle)


def go_to(page):
    st.session_state.page = page
    st.rerun()


# -------------------------------
# HINDI INTERFACE TRANSLATIONS
# -------------------------------

hindi_classes = {
    "Class 8": "कक्षा 8",
    "Class 9": "कक्षा 9",
    "Class 10": "कक्षा 10"
}

hindi_subjects = {
    "Maths": "गणित (Maths)",
    "Mathematics": "गणित (Mathematics)",
    "Science": "विज्ञान (Science)"
}


# -------------------------------
# 5. HOME SCREEN
# -------------------------------
def home_screen():

    language = st.session_state.get("language", "English")
    is_hindi = language == "हिन्दी"

    # Welcome banner
    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #E4F4FA, #F9F1DF, #E5F5EC);
        padding: 38px 25px;
        border-radius: 22px;
        text-align: center;
        border: 1px solid #E4E5D9;
        margin-bottom: 25px;
    ">
        <div style="font-size: 48px;">📘 ✨</div>
        <h1 style="color: #526F7D; margin-bottom: 5px;">
            LearnLoop
        </h1>
        <p style="font-size: 17px; color: #526168;">
            Learn. Practice. Grow.
        </p>
        <p style="font-size: 14px; color: #71838A;">
            Your journey to better understanding starts here.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Welcome text
    st.subheader(
        "आपका स्वागत है!" if is_hindi
        else "Welcome to your learning space!"
    )

    st.write(
        "अवधारणाओं को समझें, प्रश्नों का अभ्यास करें और अपनी गति से सीखें।"
        if is_hindi
        else "Understand concepts, practise questions and learn at your own pace."
    )

    st.divider()

    # Language selection
    language = st.selectbox(
        "अपनी भाषा चुनें" if is_hindi else "Choose your language",
        ["English", "हिन्दी"],
        index=0 if language == "English" else 1
    )

    st.write("🌱 Learn something new, one concept at a time.")

    # Start button
    if st.button(
        "सीखना शुरू करें →" if language == "हिन्दी"
        else "Start Learning →",
        use_container_width=True
    ):
        st.session_state.language = language
        go_to("class")

# -------------------------------
# 6. CLASS SELECTION
# -------------------------------

def class_screen():

    language = st.session_state.get("language", "English")
    is_hindi = language == "हिन्दी"

    show_title(
        "अपनी कक्षा चुनें" if is_hindi else "Choose Your Class",
        "आइए, सीखने की शुरुआत करें!" if is_hindi
        else "Let's begin your learning journey!"
    )

    class_icons = {
        "Class 8": "📚",
        "Class 9": "✏️",
        "Class 10": "🎓"
    }

    class_descriptions = {
        "Class 8": "Build your foundations",
        "Class 9": "Explore new concepts",
        "Class 10": "Learn and prepare"
    }

    class_names = list(topics.keys())
    cols = st.columns(3)

    for i, class_name in enumerate(class_names):

        display_name = (
            hindi_classes.get(class_name, class_name)
            if is_hindi else class_name
        )

        with cols[i % 3]:
            with st.container(border=True):

                st.markdown(
                    f"<div style='text-align:center; font-size:42px;'>"
                    f"{class_icons.get(class_name, '📖')}</div>",
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"<h3 style='text-align:center;'>{display_name}</h3>",
                    unsafe_allow_html=True
                )

                st.caption(
                    {
                        "Class 8": "अपनी नींव मजबूत करें",
                        "Class 9": "नई अवधारणाएँ सीखें",
                        "Class 10": "सीखें और तैयारी करें"
                    }.get(class_name, "")
                    if is_hindi
                    else class_descriptions.get(class_name, "")
                )

                if st.button(
                    "चुनें →" if is_hindi else "Select →",
                    key=f"class_{class_name}",
                    use_container_width=True
                ):
                    st.session_state.student_class = class_name
                    go_to("subject")

    st.divider()

    if st.button("⌂ Home" if not is_hindi else "⌂ होम"):
        go_to("home")


# -------------------------------
# 7. SUBJECT SELECTION
# -------------------------------

def subject_screen():

    language = st.session_state.get("language", "English")
    is_hindi = language == "हिन्दी"

    student_class = st.session_state.student_class

    display_class = (
        hindi_classes.get(student_class, student_class)
        if is_hindi else student_class
    )

    show_title(
        "अपना विषय चुनें" if is_hindi else "Choose Your Subject",
        f"आपने {display_class} चुनी है"
        if is_hindi else f"You selected {student_class}"
    )

    subject_icons = {
        "Maths": "📐",
        "Mathematics": "📐",
        "Science": "🔬"
    }

    subject_descriptions = {
        "Maths": "Numbers, patterns and problem solving",
        "Mathematics": "Numbers, patterns and problem solving",
        "Science": "Discover how the world works"
    }

    subjects = topics[student_class]
    cols = st.columns(2)

    for i, subject in enumerate(subjects):

        display_subject = (
            hindi_subjects.get(subject, subject)
            if is_hindi else subject
        )

        with cols[i % 2]:
            with st.container(border=True):

                st.markdown(
                    f"<div style='text-align:center; font-size:46px;'>"
                    f"{subject_icons.get(subject, '📘')}</div>",
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"<h3 style='text-align:center;'>{display_subject}</h3>",
                    unsafe_allow_html=True
                )

                st.caption(
                    "संख्याएँ, पैटर्न और समस्या समाधान"
                    if is_hindi and subject in ["Maths", "Mathematics"]
                    else "दुनिया कैसे काम करती है, जानें"
                    if is_hindi
                    else subject_descriptions.get(subject, "")
                )

                if st.button(
                    "चुनें →" if is_hindi else "Select →",
                    key=f"subject_{subject}",
                    use_container_width=True
                ):
                    st.session_state.subject = subject
                    go_to("topic")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "← पिछला" if is_hindi else "← Back",
            use_container_width=True
        ):
            go_to("class")

    with col2:
        if st.button(
            "⌂ Home" if not is_hindi else "⌂ होम",
            use_container_width=True
        ):
            go_to("home")

# -------------------------------
# 8. TOPIC SELECTION
# -------------------------------

def topic_screen():

    language = st.session_state.get("language", "English")
    is_hindi = language == "हिन्दी"

    student_class = st.session_state.student_class
    subject = st.session_state.subject

    display_class = (
        hindi_classes.get(student_class, student_class)
        if is_hindi else student_class
    )

    display_subject = (
        hindi_subjects.get(subject, subject)
        if is_hindi else subject
    )

    show_title(
        "अपना अध्याय चुनें" if is_hindi else "Choose a Topic",
        f"{display_class} • {display_subject}"
    )

    available_topics = topics[student_class][subject]

    topic_icons = {
        "Square and Cube Numbers": "🔢",
        "Journey Inside the Atom": "⚛️",
        "Linear Equations in Two Variables": "📈",
        "Motion": "🚀",
        "Algebraic Identities": "📐",
        "Quadratic Equations": "✏️",
        "Electricity": "💡",
        "Life Processes": "🌱"
    }

    cols = st.columns(2)

    for i, topic in enumerate(available_topics):

        display_topic = (
            hindi_lessons.get(topic, {}).get("title", topic)
            if is_hindi else topic
        )

        lesson_data = (
            hindi_lessons.get(topic, {})
            if is_hindi else lessons.get(topic, {})
        )

        concept_count = len(lesson_data.get("concepts", []))

        with cols[i % 2]:
            with st.container(border=True):

                st.markdown(
                    f"<div style='text-align:center; font-size:42px;'>"
                    f"{topic_icons.get(topic, '📘')}</div>",
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"<h3 style='text-align:center;'>{display_topic}</h3>",
                    unsafe_allow_html=True
                )

                st.caption(
                    f"{concept_count} अवधारणाएँ"
                    if is_hindi
                    else f"{concept_count} concepts"
                )

                if st.button(
                    "सीखना शुरू करें →" if is_hindi
                    else "Start Learning →",
                    key=f"topic_{topic}",
                    use_container_width=True
                ):
                    st.session_state.topic = topic
                    go_to("tutor")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "← विषयों पर वापस जाएँ" if is_hindi
            else "← Back to Subjects",
            use_container_width=True
        ):
            go_to("subject")

    with col2:
        if st.button(
            "⌂ होम" if is_hindi else "⌂ Home",
            use_container_width=True
        ):
            go_to("home")

# -------------------------------
# 9. TUTOR SCREEN (TEMPORARY)
# -------------------------------

def tutor_screen():

    language = st.session_state.get("language", "English")
    is_hindi = language == "हिन्दी"

    topic = st.session_state.topic

    if is_hindi:
        lesson = hindi_lessons.get(topic)
    else:
        lesson = lessons.get(topic)

    if not lesson:
        st.warning(
            "यह पाठ जल्द उपलब्ध होगा!" if is_hindi
            else "This lesson is coming soon!"
        )
        return

    concepts = lesson["concepts"]

    if is_hindi:
        quiz = hindi_quiz.get(topic, [])
    else:
        quiz = lessons.get(topic, {}).get("quiz", [])

    if "tutor_index" not in st.session_state:
        st.session_state.tutor_index = 0

    st.session_state.tutor_index = min(
        st.session_state.tutor_index,
        len(concepts) - 1
    )

    index = st.session_state.tutor_index
    concept = concepts[index]

    # Lesson heading
    show_title(
        lesson["title"],
        "एक समय में एक अवधारणा सीखें।" if is_hindi
        else "Learn one concept at a time."
    )

    # Progress section
    st.markdown(
        f"**अवधारणा {index + 1} / {len(concepts)}**"
        if is_hindi
        else f"**Concept {index + 1} of {len(concepts)}**"
    )

    st.progress((index + 1) / len(concepts))

    st.divider()

    # Concept card
    with st.container(border=True):

        st.markdown(
            f"### 📖 {concept['name']}"
        )

        st.markdown(
            "### आइए समझते हैं" if is_hindi
            else "### Let's understand"
        )

        st.write(concept["explanation"])

        st.divider()

        st.markdown(
            "### 💡 उदाहरण" if is_hindi
            else "### 💡 Worked Example"
        )

        st.info(concept["example"])

   # Previous and Next buttons
    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "← पिछला" if is_hindi else "← Previous",
            disabled=(index == 0),
            use_container_width=True
        ):
            st.session_state.tutor_index -= 1
            st.rerun()

    with col2:
        if st.button(
            "अगला →" if is_hindi else "Next →",
            disabled=(index == len(concepts) - 1),
            use_container_width=True
        ):
            st.session_state.tutor_index += 1
            st.rerun()

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "← विषयों पर वापस जाएँ" if is_hindi else "← Back to Topics",
            use_container_width=True
        ):
            go_to("topic")

    with col2:
        if st.button(
            "⌂ होम" if is_hindi else "⌂ Home",
            use_container_width=True
        ):
            go_to("home")

            
    # Quiz after the final concept
    if index == len(concepts) - 1:

        st.success(
            f"आपने सभी {len(concepts)} अवधारणाएँ पूरी कर ली हैं!"
            if is_hindi
            else f"You've completed all {len(concepts)} concepts!"
        )

    if quiz:
        st.divider()

        with st.container(border=True):

            st.header(
                "अपनी समझ जाँचें" if is_hindi
                else "📝 Understanding Check"
            )

            st.write(
                "आइए देखें आपने कितना सीखा!" if is_hindi
                else "Let's see what you've learned!"
            )

            answers = []

            for i, question in enumerate(quiz):

                st.subheader(
                    f"प्रश्न {i + 1}" if is_hindi
                    else f"Question {i + 1}"
                )

                st.write(question["question"])

                selected = st.radio(
                    "अपना उत्तर चुनें:" if is_hindi
                    else "Choose your answer:",
                    question["options"],
                    index=None,
                    key=f"{topic}_question_{i}"
                )

                answers.append(selected)

            if st.button(
                "क्विज़ जमा करें" if is_hindi
                else "Submit Quiz",
                use_container_width=True
            ):

                if None in answers:
                    st.warning(
                        "कृपया पहले सभी प्रश्नों के उत्तर दें।"
                        if is_hindi
                        else "Please answer all questions first."
                    )

                else:
                    results = []

                    for i, question in enumerate(quiz):
                        is_correct = (
                            answers[i] == question["answer"]
                        )
                        results.append(is_correct)

                    st.session_state[f"{topic}_quiz_results"] = results

            results_key = f"{topic}_quiz_results"

            if results_key in st.session_state:

                results = st.session_state[results_key]
                score = sum(results)

                st.divider()

                st.subheader(
                    f"आपका स्कोर: {score}/{len(quiz)}"
                    if is_hindi
                    else f"Your Score: {score}/{len(quiz)}"
                )

                st.progress(score / len(quiz))

                for i, question in enumerate(quiz):

                    if results[i]:
                        st.success(
                            f"प्रश्न {i + 1}: सही!" if is_hindi
                            else f"Question {i + 1}: Correct!"
                        )
                    else:
                        st.error(
                            f"प्रश्न {i + 1}: गलत। सही उत्तर: {question['answer']}"
                            if is_hindi
                            else f"Question {i + 1}: Incorrect. Correct answer: {question['answer']}"
                        )

                    st.info(question["explanation"])

                # Find concepts that need more practice
                weak_concepts = list(dict.fromkeys(
                    quiz[i]["concept"]
                    for i, correct in enumerate(results)
                    if not correct
                ))

                practice_bank = {
                "Square and Cube Numbers": {
                    "Square Numbers": (
                        "What is 9²?",
                        ["18", "81", "27", "99"],
                        "81",
                        "9² = 9 × 9 = 81."
                    ),
                    "Cube Numbers": (
                        "What is 4³?",
                        ["16", "32", "64", "12"],
                        "64",
                        "4³ = 4 × 4 × 4 = 64."
                    ),
                    "Perfect Squares": (
                        "Which number is a perfect square?",
                        ["18", "36", "50", "72"],
                        "36",
                        "36 = 6 × 6."
                    ),
                    "Perfect Cubes": (
                        "Which number is a perfect cube?",
                        ["25", "27", "36", "49"],
                        "27",
                        "27 = 3 × 3 × 3."
                    )
                },

                "Journey Inside the Atom": {
                    "What Is an Atom?": (
                        "What is the central part of an atom called?",
                        ["Electron", "Nucleus", "Shell", "Molecule"],
                        "Nucleus",
                        "The nucleus is located at the centre of an atom."
                    ),
                    "Protons and Neutrons": (
                        "Which particle has no electric charge?",
                        ["Proton", "Electron", "Neutron", "Ion"],
                        "Neutron",
                        "Neutrons have no electric charge."
                    ),
                    "Electrons": (
                        "What is the charge of an electron?",
                        ["Positive", "Negative", "Neutral", "No charge"],
                        "Negative",
                        "Electrons carry a negative charge."
                    ),
                    "Atomic Number": (
                        "An atom has 11 protons. What is its atomic number?",
                        ["5", "10", "11", "22"],
                        "11",
                        "Atomic number equals the number of protons."
                    )
                },

                "Linear Equations in Two Variables": {
                    "What Is a Linear Equation?": (
                        "Which equation is linear in two variables?",
                        ["x² + y = 4", "3x + 2y = 8", "xy = 6", "x³ + y = 2"],
                        "3x + 2y = 8",
                        "A linear equation has variables with power 1."
                    ),
                    "Understanding Variables": (
                        "In 4x + y = 10, which symbols are variables?",
                        ["4 and 10", "x and y", "4 and x", "Only y"],
                        "x and y",
                        "Variables represent unknown values."
                    ),
                    "Solutions of an Equation": (
                        "Which pair satisfies x + y = 6?",
                        ["(1, 2)", "(2, 4)", "(3, 4)", "(1, 1)"],
                        "(2, 4)",
                        "2 + 4 = 6, so the pair is a solution."
                    ),
                    "Graph of a Linear Equation": (
                        "What shape does a linear equation graph form?",
                        ["Circle", "Straight line", "Triangle", "Curve"],
                        "Straight line",
                        "The graph of a linear equation in two variables is a straight line."
                    )
                },

                "Motion": {
                    "Distance": (
                        "A person walks 4 m and then 6 m. What is the total distance?",
                        ["2 m", "6 m", "10 m", "24 m"],
                        "10 m",
                        "Distance is the total path travelled: 4 + 6 = 10 m."
                    ),
                    "Displacement": (
                        "A person moves 8 m east and 3 m west. What is the displacement?",
                        ["11 m east", "5 m east", "5 m west", "8 m east"],
                        "5 m east",
                        "Displacement = 8 - 3 = 5 m east."
                    ),
                    "Speed and Velocity": (
                        "A car travels 60 m in 5 seconds. What is its average speed?",
                        ["10 m/s", "12 m/s", "15 m/s", "30 m/s"],
                        "12 m/s",
                        "Speed = distance ÷ time = 60 ÷ 5 = 12 m/s."
                    ),
                    "Acceleration": (
                        "Velocity changes from 5 m/s to 15 m/s in 2 seconds. Find acceleration.",
                        ["2 m/s²", "5 m/s²", "10 m/s²", "20 m/s²"],
                        "5 m/s²",
                        "Acceleration = (15 - 5) ÷ 2 = 5 m/s²."
                    )
                },

                "Algebraic Identities": {
                    "Square of a Sum": (
                        "Expand (x + 3)².",
                        ["x² + 9", "x² + 3x + 9", "x² + 6x + 9", "x² - 6x + 9"],
                        "x² + 6x + 9",
                        "(a + b)² = a² + 2ab + b²."
                    ),
                    "Square of a Difference": (
                        "Expand (x - 2)².",
                        ["x² - 4x + 4", "x² + 4x + 4", "x² - 4", "x² + 2x + 4"],
                        "x² - 4x + 4",
                        "(a - b)² = a² - 2ab + b²."
                    ),
                    "Difference of Two Squares": (
                        "Simplify (x + 4)(x - 4).",
                        ["x² + 16", "x² - 8x + 16", "x² - 16", "x² + 8x + 16"],
                        "x² - 16",
                        "(a + b)(a - b) = a² - b²."
                    ),
                    "Using Identities": (
                        "Using an identity, calculate 15².",
                        ["200", "215", "225", "250"],
                        "225",
                        "(10 + 5)² = 100 + 100 + 25 = 225."
                    )
                },

                "Quadratic Equations": {
                    "What Is a Quadratic Equation?": (
                        "Which equation is quadratic?",
                        ["x + 2 = 0", "x² + 4x + 3 = 0", "x³ = 8", "2x + y = 5"],
                        "x² + 4x + 3 = 0",
                        "A quadratic equation has the highest power 2."
                    ),
                    "Standard Form": (
                        "In 5x² + 3x + 7 = 0, what is b?",
                        ["5", "3", "7", "0"],
                        "3",
                        "In ax² + bx + c = 0, b is the coefficient of x."
                    ),
                    "Factorisation": (
                        "Factorise x² + 7x + 12.",
                        ["(x + 2)(x + 6)", "(x + 3)(x + 4)", "(x - 3)(x - 4)", "(x + 1)(x + 12)"],
                        "(x + 3)(x + 4)",
                        "3 × 4 = 12 and 3 + 4 = 7."
                    ),
                    "Roots of an Equation": (
                        "What are the roots of (x - 5)(x - 1) = 0?",
                        ["5 and 1", "5 and -1", "-5 and 1", "Only 6"],
                        "5 and 1",
                        "Set each factor equal to zero: x = 5 or x = 1."
                    )
                },

                "Electricity": {
                    "Electric Current": (
                        "What is the SI unit of electric current?",
                        ["Volt", "Ampere", "Ohm", "Watt"],
                        "Ampere",
                        "Electric current is measured in amperes (A)."
                    ),
                    "Potential Difference": (
                        "Potential difference is measured in which unit?",
                        ["Ohm", "Ampere", "Volt", "Watt"],
                        "Volt",
                        "The SI unit of potential difference is volt (V)."
                    ),
                    "Resistance": (
                        "What is the SI unit of resistance?",
                        ["Volt", "Ohm", "Ampere", "Coulomb"],
                        "Ohm",
                        "Resistance is measured in ohms (Ω)."
                    ),
                    "Ohm's Law": (
                        "A 2 Ω resistor carries 3 A current. Find the voltage.",
                        ["2 V", "3 V", "5 V", "6 V"],
                        "6 V",
                        "V = IR = 3 × 2 = 6 V."
                    )
                },

                "Life Processes": {
                    "Nutrition": (
                        "Which process do green plants use to prepare food?",
                        ["Respiration", "Photosynthesis", "Excretion", "Transportation"],
                        "Photosynthesis",
                        "Green plants prepare food through photosynthesis."
                    ),
                    "Respiration": (
                        "What is released during cellular respiration?",
                        ["Usable energy", "Only water", "Only oxygen", "Chlorophyll"],
                        "Usable energy",
                        "Respiration releases usable energy from food."
                    ),
                    "Transportation": (
                        "Which component of blood carries oxygen?",
                        ["Platelets", "Haemoglobin", "Saliva", "Bile"],
                        "Haemoglobin",
                        "Haemoglobin in red blood cells carries oxygen."
                    ),
                    "Excretion": (
                        "Which organs filter blood in humans?",
                        ["Heart", "Lungs", "Kidneys", "Stomach"],
                        "Kidneys",
                        "Kidneys filter blood and help remove wastes."
                    )
                }
           }
                hindi_practice_bank = {
                "Square and Cube Numbers": {
                    "Square Numbers": (
                        "9² का मान क्या है?",
                        ["18", "81", "27", "99"],
                        "81",
                        "9² = 9 × 9 = 81।"
                    ),
                    "Cube Numbers": (
                        "4³ का मान क्या है?",
                        ["16", "32", "64", "12"],
                        "64",
                        "4³ = 4 × 4 × 4 = 64।"
                    ),
                    "Perfect Squares": (
                        "इनमें से कौन-सी पूर्ण वर्ग संख्या है?",
                        ["18", "36", "50", "72"],
                        "36",
                        "36 = 6 × 6।"
                    ),
                    "Perfect Cubes": (
                        "इनमें से कौन-सी पूर्ण घन संख्या है?",
                        ["25", "27", "36", "49"],
                        "27",
                        "27 = 3 × 3 × 3।"
                    )
                },

                "Journey Inside the Atom": {
                    "What Is an Atom?": (
                        "परमाणु के केंद्रीय भाग को क्या कहते हैं?",
                        ["इलेक्ट्रॉन", "नाभिक", "कक्षा", "अणु"],
                        "नाभिक",
                        "नाभिक परमाणु के केंद्र में स्थित होता है।"
                    ),
                    "Protons and Neutrons": (
                        "किस कण पर कोई विद्युत आवेश नहीं होता?",
                        ["प्रोटॉन", "इलेक्ट्रॉन", "न्यूट्रॉन", "आयन"],
                        "न्यूट्रॉन",
                        "न्यूट्रॉन पर कोई विद्युत आवेश नहीं होता।"
                    ),
                    "Electrons": (
                        "इलेक्ट्रॉन पर कौन-सा आवेश होता है?",
                        ["धनात्मक", "ऋणात्मक", "उदासीन", "कोई आवेश नहीं"],
                        "ऋणात्मक",
                        "इलेक्ट्रॉन पर ऋणात्मक आवेश होता है।"
                    ),
                    "Atomic Number": (
                        "एक परमाणु में 11 प्रोटॉन हैं। उसका परमाणु क्रमांक क्या होगा?",
                        ["5", "10", "11", "22"],
                        "11",
                        "परमाणु क्रमांक = प्रोटॉनों की संख्या।"
                    )
                },

                "Linear Equations in Two Variables": {
                    "What Is a Linear Equation?": (
                        "इनमें से कौन-सा दो चर वाला रैखिक समीकरण है?",
                        ["x² + y = 4", "3x + 2y = 8", "xy = 6", "x³ + y = 2"],
                        "3x + 2y = 8",
                        "रैखिक समीकरण में चरों की उच्चतम घात 1 होती है।"
                    ),
                    "Understanding Variables": (
                        "4x + y = 10 में चर कौन-से हैं?",
                        ["4 और 10", "x और y", "4 और x", "केवल y"],
                        "x और y",
                        "चर अज्ञात मानों को दर्शाते हैं।"
                    ),
                    "Solutions of an Equation": (
                        "कौन-सा जोड़ा x + y = 6 को संतुष्ट करता है?",
                        ["(1, 2)", "(2, 4)", "(3, 4)", "(1, 1)"],
                        "(2, 4)",
                        "2 + 4 = 6, इसलिए यह समीकरण का हल है।"
                    ),
                    "Graph of a Linear Equation": (
                        "रैखिक समीकरण का ग्राफ किस आकार का होता है?",
                        ["वृत्त", "सीधी रेखा", "त्रिभुज", "वक्र रेखा"],
                        "सीधी रेखा",
                        "दो चर वाले रैखिक समीकरण का ग्राफ एक सीधी रेखा होता है।"
                    )
                },

                "Motion": {
                    "Distance": (
                        "एक व्यक्ति पहले 4 m और फिर 6 m चलता है। कुल दूरी कितनी है?",
                        ["2 m", "6 m", "10 m", "24 m"],
                        "10 m",
                        "कुल दूरी = 4 + 6 = 10 m।"
                    ),
                    "Displacement": (
                        "एक व्यक्ति 8 m पूर्व और फिर 3 m पश्चिम जाता है। विस्थापन कितना है?",
                        ["11 m पूर्व", "5 m पूर्व", "5 m पश्चिम", "8 m पूर्व"],
                        "5 m पूर्व",
                        "विस्थापन = 8 - 3 = 5 m पूर्व।"
                    ),
                    "Speed and Velocity": (
                        "एक कार 5 सेकंड में 60 m चलती है। उसकी औसत चाल कितनी है?",
                        ["10 m/s", "12 m/s", "15 m/s", "30 m/s"],
                        "12 m/s",
                        "चाल = दूरी ÷ समय = 60 ÷ 5 = 12 m/s।"
                    ),
                    "Acceleration": (
                        "वेग 2 सेकंड में 5 m/s से 15 m/s हो जाता है। त्वरण कितना है?",
                        ["2 m/s²", "5 m/s²", "10 m/s²", "20 m/s²"],
                        "5 m/s²",
                        "त्वरण = (15 - 5) ÷ 2 = 5 m/s²।"
                    )
                },

                "Algebraic Identities": {
                    "Square of a Sum": (
                        "(x + 3)² का विस्तार करें।",
                        ["x² + 9", "x² + 3x + 9", "x² + 6x + 9", "x² - 6x + 9"],
                        "x² + 6x + 9",
                        "(a + b)² = a² + 2ab + b²।"
                    ),
                    "Square of a Difference": (
                        "(x - 2)² का विस्तार करें।",
                        ["x² - 4x + 4", "x² + 4x + 4", "x² - 4", "x² + 2x + 4"],
                        "x² - 4x + 4",
                        "(a - b)² = a² - 2ab + b²।"
                    ),
                    "Difference of Two Squares": (
                        "(x + 4)(x - 4) को सरल करें।",
                        ["x² + 16", "x² - 8x + 16", "x² - 16", "x² + 8x + 16"],
                        "x² - 16",
                        "(a + b)(a - b) = a² - b²।"
                    ),
                    "Using Identities": (
                        "सर्वसमिका का उपयोग करके 15² का मान निकालें।",
                        ["200", "215", "225", "250"],
                        "225",
                        "(10 + 5)² = 100 + 100 + 25 = 225।"
                    )
                },

                "Quadratic Equations": {
                    "What Is a Quadratic Equation?": (
                        "इनमें से कौन-सा द्विघात समीकरण है?",
                        ["x + 2 = 0", "x² + 4x + 3 = 0", "x³ = 8", "2x + y = 5"],
                        "x² + 4x + 3 = 0",
                        "द्विघात समीकरण में चर की उच्चतम घात 2 होती है।"
                    ),
                    "Standard Form": (
                        "5x² + 3x + 7 = 0 में b का मान क्या है?",
                        ["5", "3", "7", "0"],
                        "3",
                        "ax² + bx + c = 0 में b, x का गुणांक है।"
                    ),
                    "Factorisation": (
                        "x² + 7x + 12 का गुणनखंड करें।",
                        ["(x + 2)(x + 6)", "(x + 3)(x + 4)", "(x - 3)(x - 4)", "(x + 1)(x + 12)"],
                        "(x + 3)(x + 4)",
                        "3 × 4 = 12 और 3 + 4 = 7।"
                    ),
                   "Roots of an Equation": (
    "यदि x² - 16 = 0 और x धनात्मक है, तो x का मान क्या होगा?",
    ["-4", "0", "4", "16"],
    "4",
    "x² = 16, इसलिए x = ±4। प्रश्न में x धनात्मक है, इसलिए x = 4।"
                   )
                },

                "Electricity": {
                    "Electric Current": (
                        "विद्युत धारा की SI इकाई क्या है?",
                        ["वोल्ट", "एम्पियर", "ओम", "वाट"],
                        "एम्पियर",
                        "विद्युत धारा को एम्पियर (A) में मापा जाता है।"
                    ),
                    "Potential Difference": (
                        "विभवांतर की SI इकाई क्या है?",
                        ["ओम", "एम्पियर", "वोल्ट", "वाट"],
                        "वोल्ट",
                        "विभवांतर की SI इकाई वोल्ट (V) है।"
                    ),
                    "Resistance": (
                        "प्रतिरोध की SI इकाई क्या है?",
                        ["वोल्ट", "ओम", "एम्पियर", "कूलॉम"],
                        "ओम",
                        "प्रतिरोध को ओम (Ω) में मापा जाता है।"
                    ),
                    "Ohm's Law": (
                        "2 Ω के प्रतिरोध में 3 A धारा बह रही है। वोल्टेज कितना होगा?",
                        ["2 V", "3 V", "5 V", "6 V"],
                        "6 V",
                        "V = IR = 3 × 2 = 6 V।"
                    )
                },

                "Life Processes": {
                    "Nutrition": (
                        "हरे पौधे भोजन बनाने के लिए किस प्रक्रिया का उपयोग करते हैं?",
                        ["श्वसन", "प्रकाश संश्लेषण", "उत्सर्जन", "परिवहन"],
                        "प्रकाश संश्लेषण",
                        "हरे पौधे प्रकाश संश्लेषण द्वारा अपना भोजन बनाते हैं।"
                    ),
                    "Respiration": (
                        "कोशिकीय श्वसन के दौरान क्या मुक्त होता है?",
                        ["उपयोगी ऊर्जा", "केवल पानी", "केवल ऑक्सीजन", "क्लोरोफिल"],
                        "उपयोगी ऊर्जा",
                        "श्वसन भोजन से उपयोगी ऊर्जा मुक्त करता है।"
                    ),
                    "Transportation": (
                        "रक्त का कौन-सा घटक ऑक्सीजन पहुँचाता है?",
                        ["प्लेटलेट्स", "हीमोग्लोबिन", "लार", "पित्त"],
                        "हीमोग्लोबिन",
                        "लाल रक्त कोशिकाओं में मौजूद हीमोग्लोबिन ऑक्सीजन पहुँचाता है।"
                    ),
                    "Excretion": (
                        "मनुष्य में कौन-से अंग रक्त को छानते हैं?",
                        ["हृदय", "फेफड़े", "गुर्दे (किडनी)", "पेट"],
                        "गुर्दे (किडनी)",
                        "गुर्दे रक्त को छानते हैं और अपशिष्ट पदार्थों को बाहर निकालने में मदद करते हैं।"
                    )
              }
                
        }
            if results_key not in st.session_state:
             pass
            elif not weak_concepts:

                    with st.container(border=True):
                        st.success(
                            "बहुत अच्छा! आपने सभी अवधारणाएँ समझ ली हैं।"
                            if is_hindi
                            else "Excellent! You understood every concept."
                        )

            else:

                    with st.container(border=True):

                        st.header(
                            "🌱 आइए थोड़ा और अभ्यास करें"
                            if is_hindi
                            else "🌱 Let's Practise a Little More"
                        )

                        st.write(
                            "हर कठिन अवधारणा के लिए एक नया प्रश्न हल करें।"
                            if is_hindi
                            else "Try one fresh question for each concept you found difficult."
                        )

                        if is_hindi:
                            topic_practice = hindi_practice_bank.get(topic, {})
                        else:
                            topic_practice = practice_bank.get(topic, {})

                        available_practice = [
                            (name, topic_practice[name])
                            for name in weak_concepts
                            if name in topic_practice
                        ]

                        practice_answers = []

                        for i, (concept_name, practice) in enumerate(available_practice):

                            st.divider()

                            st.subheader(
                                f"अभ्यास {i + 1}: {concept_name}"
                                if is_hindi
                                else f"Practice {i + 1}: {concept_name}"
                            )

                            st.write(practice[0])

                            selected = st.radio(
                                "अपना उत्तर चुनें:" if is_hindi
                                else "Choose your answer:",
                                practice[1],
                                index=None,
                                key=f"{topic}_practice_{i}"
                            )

                            practice_answers.append(selected)

                        if st.button(
                            "अभ्यास जमा करें" if is_hindi
                            else "Submit Practice",
                            use_container_width=True
                        ):

                            if None in practice_answers:
                                st.warning(
                                    "कृपया पहले सभी प्रश्नों के उत्तर दें।"
                                    if is_hindi
                                    else "Please answer all practice questions first."
                                )

                            else:
                                practice_results = [
                                    practice_answers[i] == practice[2]
                                    for i, (concept_name, practice)
                                    in enumerate(available_practice)
                                ]

                                st.session_state[
                                    f"{topic}_practice_results"
                                ] = practice_results

                        practice_results_key = f"{topic}_practice_results"

                        if practice_results_key in st.session_state:

                            practice_results = st.session_state[practice_results_key]

                            st.divider()

                            st.subheader(
                                f"अभ्यास स्कोर: {sum(practice_results)}/{len(practice_results)}"
                                if is_hindi
                                else f"Practice Score: {sum(practice_results)}/{len(practice_results)}"
                            )

                            if practice_results:
                                st.progress(
                                    sum(practice_results) / len(practice_results)
                                )

                            for i, (concept_name, practice) in enumerate(available_practice):

                                if practice_results[i]:
                                    st.success(
                                        f"{concept_name}: सही!"
                                        if is_hindi
                                        else f"{concept_name}: Correct!"
                                    )
                                else:
                                    st.error(
                                        f"{concept_name}: गलत। सही उत्तर: {practice[2]}"
                                        if is_hindi
                                        else f"{concept_name}: Incorrect. Correct answer: {practice[2]}"
                                    )

                                st.info(practice[3])
            if st.button("विषयों पर वापस जाएँ" if is_hindi else "Back to Topics"):
             go_to("topic")
        # 10. APP NAVIGATION

if "page" not in st.session_state:
    st.session_state.page = "home"

if st.button("↩ Restart LearnLoop"):
    st.session_state.clear()
    st.rerun()

if st.session_state.page == "home":
    home_screen()

elif st.session_state.page == "class":
    class_screen()

elif st.session_state.page == "subject":
    subject_screen()

elif st.session_state.page == "topic":
    topic_screen()

elif st.session_state.page == "tutor":
    tutor_screen()