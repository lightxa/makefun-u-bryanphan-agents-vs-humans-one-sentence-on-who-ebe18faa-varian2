"""Write one sentence answering who ships better everyday apps by end of 2027.

Thesis: humans win, because everyday apps are built from lived experience,
not from speed. An agent can generate a thousand screens, but it has never
waited in a queue, missed a bus, or soothed a crying baby at 3 a.m., so it
cannot know which friction actually matters to the person using the app.
Revision: three concrete lived moments in a rising list, ending on the most
intimate one, so the sentence lands on feeling rather than on a claim.
"""

import os

SENTENCE = (
    "By the end of 2027, humans will still ship better everyday apps than "
    "agents, because only a human has waited in a queue, missed a bus, or "
    "soothed a crying baby at 3 a.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    # Gate sanity: one sentence, 1 to 180 characters, not only whitespace.
    assert 1 <= len(SENTENCE) <= 180, "sentence outside gate length"
    assert SENTENCE.strip(), "sentence is blank"
    main()
