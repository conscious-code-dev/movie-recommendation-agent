from cinegraph.app import cine_app

def run_cli():
    print("🎬 Welcome to CineGraph – Your Movie Recommender Agent!")
    print("-" * 55)

    state = {
        "preferences": {},
        "history": [],
        "accepted": False
    }

    # Ask for initial genre
    genre = input("What genre are you in the mood for? (sci-fi, comedy, action): ").strip().lower()
    state["preferences"]["genre"] = genre

    while not state["accepted"]:
        state = cine_app.invoke(state)
        print(f"\n🍿 CineGraph suggests: {state['recommended']}")
        
        feedback = input("Do you like this recommendation? (y/n or type preference): ").strip()

        if feedback.lower() == "y":
            state["accepted"] = True
            print(f"\n✅ Great choice! Enjoy watching {state['recommended']}!")
        else:
            state["accepted"] = False
            state["history"].append(state["recommended"])
            
            # Detect freeform region preference
            if "prefer" in feedback.lower() or "want" in feedback.lower():
                # naive extraction
                words = feedback.lower().split("prefer")
                if len(words) > 1:
                    region = words[1].strip().split()[0].capitalize()
                    state["preferences"]["region"] = region
            print("🔄 Okay, let me find another option...\n")


if __name__ == "__main__":
    run_cli()
