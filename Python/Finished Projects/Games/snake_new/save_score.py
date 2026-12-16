from pathlib import Path

try:
    SCRIPT_DIR = Path(__file__).resolve().parent
    SCORE_FILE = SCRIPT_DIR / "scores.txt"
    print("Successfully loaded the highscore file")
except Exception as e:
    print(f"Error {e} while trying to load the highscore file")


def load_score():
    global SCORE_FILE

    with open(SCORE_FILE, "r", encoding="utf-8") as f:
        score = f.read().strip()
        return int(score) if score else 0


def save_score(score=0):
    global SCORE_FILE
    old_highscore = load_score()
    print(old_highscore)

    if score <= old_highscore:
        return False, old_highscore

    with open(SCORE_FILE, "w", encoding="utf-8") as f:
        f.write(str(score))
        return True, score


_, highscore = save_score()
print(f"Initial highscore: {highscore}")
