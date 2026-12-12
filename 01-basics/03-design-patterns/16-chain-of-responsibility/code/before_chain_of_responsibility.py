def approve(percent: int, away: set[str]) -> str:
    if percent <= 10:
        person = "desk"
    elif percent <= 25:
        person = "manager"
    elif percent <= 50:
        person = "owner"
    else:
        return f"Nobody can approve {percent}%"
    if person in away:
        return f"Waiting for the {person}..."  # nobody else is asked
    return f"{person} approved {percent}%"


if __name__ == "__main__":
    print(approve(5, away={"manager"}))
    print(approve(20, away={"manager"}))  # the owner could do it
