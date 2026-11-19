from pathlib import Path

from study_system.db_manager import StudyBankDB

TEST_DB_PATH = Path("data/db/study_bank_test.db")

DUMMY_ITEMS = [
    # --- Content Flashcards (Short & Long for container resize testing) ---
    {
        "major": "Computer Engineering",
        "subject": "Digital Systems (Test)",
        "item_type": "content_note",
        "question_type": None,
        "subject_tags": ["Module 1: UI Stress Test > Flashcards > Short Note"],
        "related_content_labels": ["dummy_note", "short_card"],
        "relevancy": "core",
        "difficulty": 1,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "Dummy Concept Card:\n1. Clipped Mode: Hides everything after the colon.\n2. Blanks Mode: Masks longer technical words like representation and $2^n - 1$.",
        "options": None,
        "answer": None,
        "explanation": "Short flashcard for testing 3D flip animation.",
    },
    {
        "major": "Computer Engineering",
        "subject": "Digital Systems (Test)",
        "item_type": "content_note",
        "question_type": None,
        "subject_tags": ["Module 1: UI Stress Test > Flashcards > Long Note"],
        "related_content_labels": ["dummy_note", "overflow_test"],
        "relevancy": "core",
        "difficulty": 3,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "Long Flashcard Overflow Test:\n1. First Section: Verifies that the parent card container grows dynamically instead of extruding content on mobile screens.\n2. Second Section: Tests line wrapping and vertical breathing room at the bottom of the viewport.\n3. Third Section: Includes inline math like $F(A,B,C) = A'B + BC'$ and hexadecimal $FF_{16} = 255_{10}$.\n4. Fourth Section: Final line to confirm clean spacing above the Back and Next buttons.",
        "options": None,
        "answer": None,
        "explanation": "Long flashcard for testing container resizing.",
    },
    # --- True / False ---
    {
        "major": "Computer Engineering",
        "subject": "Digital Systems (Test)",
        "item_type": "question",
        "question_type": "true_false",
        "subject_tags": ["Module 1: UI Stress Test > Choice Types > True False"],
        "related_content_labels": ["binary", "dummy"],
        "relevancy": "core",
        "difficulty": 1,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "In a 4-bit unsigned binary system, the maximum representable value is $15_{10}$.",
        "options": [["True", True], ["False", False]],
        "answer": None,
        "explanation": "With 4 unsigned bits, values range from $0$ to $2^4 - 1 = 15$.",
    },
    # --- Single Choice (Short options) ---
    {
        "major": "Computer Engineering",
        "subject": "Digital Systems (Test)",
        "item_type": "question",
        "question_type": "single_choice",
        "subject_tags": ["Module 1: UI Stress Test > Choice Types > Short Pills"],
        "related_content_labels": ["twos_complement", "pill_sizing"],
        "relevancy": "core",
        "difficulty": 2,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "What is the decimal value of the 4-bit two's complement number $1011_2$?",
        "options": [
            ["$-5_{10}$", True],
            ["$-3_{10}$", False],
            ["$+11_{10}$", False],
            ["$-7_{10}$", False],
        ],
        "answer": None,
        "explanation": "Weight of MSB is $-8$: $-8 + 2 + 1 = -5_{10}$.",
    },
    # --- Single Choice (Long options for wrapping & proportion testing) ---
    {
        "major": "Computer Engineering",
        "subject": "Digital Systems (Test)",
        "item_type": "question",
        "question_type": "single_choice",
        "subject_tags": ["Module 2: Edge Cases > Long Text > Multi-Line Options"],
        "related_content_labels": ["layout_test", "long_pills"],
        "relevancy": "core",
        "difficulty": 3,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "Which statement best tests how multi-line option pills wrap and align on narrow mobile viewports?",
        "options": [
            [
                "This is the correct option and it is intentionally longer so you can inspect text wrapping and pill padding.",
                True,
            ],
            ["Short distractor.", False],
            [
                "Medium-length distractor to compare horizontal uniformity against longer pills.",
                False,
            ],
            [
                "Another slightly longer incorrect option designed to test vertical spacing between stacked pills.",
                False,
            ],
        ],
        "answer": None,
        "explanation": "Tests mixed short and multi-line option pills.",
    },
    # --- Multiple Choice (Tests Pre-Verify Chosen State + Verify Button) ---
    {
        "major": "Computer Engineering",
        "subject": "Digital Systems (Test)",
        "item_type": "question",
        "question_type": "multiple_choice",
        "subject_tags": ["Module 2: Edge Cases > Choice Types > Multi-Select"],
        "related_content_labels": ["universal_gates", "chosen_state"],
        "relevancy": "core",
        "difficulty": 3,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "Select all logic gates that are functionally complete (universal):",
        "options": [
            ["NAND Gate", True],
            ["NOR Gate", True],
            ["AND Gate", False],
            ["XOR Gate", False],
        ],
        "answer": None,
        "explanation": "Both NAND and NOR can implement NOT, AND, and OR independently.",
    },
    # --- Short Answer (Tests Flip-to-Reveal & Self-Grading) ---
    {
        "major": "Computer Engineering",
        "subject": "Digital Systems (Test)",
        "item_type": "question",
        "question_type": "short_answer",
        "subject_tags": ["Module 2: Edge Cases > Non-Option > Short Answer"],
        "related_content_labels": ["de_morgan"],
        "relevancy": "core",
        "difficulty": 2,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "State De Morgan's first theorem for two variables $A$ and $B$.",
        "options": None,
        "answer": "$(A \\cdot B)' = A' + B'$",
        "explanation": "The complement of a product equals the sum of the complements.",
    },
    # --- Calculation ---
    {
        "major": "Computer Engineering",
        "subject": "Digital Systems (Test)",
        "item_type": "question",
        "question_type": "calculation",
        "subject_tags": ["Module 2: Edge Cases > Non-Option > Calculation"],
        "related_content_labels": ["hex_conversion"],
        "relevancy": "core",
        "difficulty": 4,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "Convert $2A_{16}$ to binary and decimal.",
        "options": None,
        "answer": "Binary: $0010\\,1010_2$ | Decimal: $42_{10}$",
        "explanation": "$2 \\times 16 + 10 = 42_{10}$.",
    },
    # --- Open Ended ---
    {
        "major": "Computer Engineering",
        "subject": "Digital Systems (Test)",
        "item_type": "question",
        "question_type": "open_ended",
        "subject_tags": ["Module 2: Edge Cases > Non-Option > Open Ended"],
        "related_content_labels": ["static_hazard"],
        "relevancy": "supplementary",
        "difficulty": 5,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "Briefly explain how a consensus term eliminates a static-1 hazard in a Karnaugh map.",
        "options": None,
        "answer": "Adding the redundant consensus loop bridges two adjacent 1-cells belonging to separate groups, keeping the output high during single-variable transitions.",
        "explanation": "Prevents momentary 0-glitches caused by inverter propagation delay.",
    },
    # --- Second Course & Second Major (Tests Screen 1 Selector Switching) ---
    {
        "major": "Computer Engineering",
        "subject": "Algorithms (Test)",
        "item_type": "question",
        "question_type": "single_choice",
        "subject_tags": ["Module 1: Complexity > Big-O"],
        "related_content_labels": ["big_o", "sorting"],
        "relevancy": "core",
        "difficulty": 2,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "What is the worst-case time complexity of Merge Sort?",
        "options": [
            ["$O(n \\log n)$", True],
            ["$O(n^2)$", False],
            ["$O(n)$", False],
            ["$O(\\log n)$", False],
        ],
        "answer": None,
        "explanation": "Merge Sort always divides the array in half and merges in linear time.",
    },
    {
        "major": "Electrical Engineering (Test)",
        "subject": "Circuit Analysis (Test)",
        "item_type": "question",
        "question_type": "true_false",
        "subject_tags": ["Module 1: DC Circuits > Ohm's Law"],
        "related_content_labels": ["ohms_law"],
        "relevancy": "core",
        "difficulty": 1,
        "source_reference": {
            "origin": "synthesized",
            "source_name": "Dummy Seed",
            "location": "Test",
        },
        "prompt": "According to Ohm's Law, $V = I \\cdot R$.",
        "options": [["True", True], ["False", False]],
        "answer": None,
        "explanation": "Voltage equals current times resistance.",
    },
]


def main() -> None:
    for p in TEST_DB_PATH.parent.glob("study_bank_test.db*"):
        p.unlink()

    db = StudyBankDB(db_path=TEST_DB_PATH)
    inserted = 0
    for item in DUMMY_ITEMS:
        res = db.add_item(item, force_similar=True)
        if res["status"] == "inserted":
            inserted += 1
    db.refresh_tag_metrics()
    db.close()
    print(f"Created dummy DB at {TEST_DB_PATH} with {inserted} items.")


if __name__ == "__main__":
    main()
