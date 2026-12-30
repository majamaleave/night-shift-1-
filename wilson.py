TRIGGER_WORD = "wilson"
TEACHER_NAME = "Zane"


def run_greeting() -> None:
    """Hälsar på läraren om rätt triggerord anges."""
    user_input = input("Ange kodord: ").strip().lower()

    if user_input == TRIGGER_WORD:
        print(f"Hej {TEACHER_NAME}! Tack för att du är här, You saved us! :)")


if __name__ == "__main__":
    run_greeting()