def summarize_visits(visits):
    counts = {}

    for visit in visits:
        visit = visit.strip().lower()
        for ch in ",.?!":
            visit = visit.replace(ch, "")

        if visit in counts:
            counts[visit] += 1
        else:
            counts[visit] = 1

    total = len(visits)
    unique_users = len(counts)

    one_time = set()
    returning = set()
    for user, count in counts.items():
        if count == 1:
            one_time.add(user)
        else:
            returning.add(user)

    ranking = sorted(counts.items(), key=lambda x: (-x[1], x[0]))

    if ranking:
        most_active = ranking[0][0]
    else:
        most_active = None

    return {
        "total": total,
        "unique_users": unique_users,
        "most_active": most_active,
        "one_time": one_time,
        "returning": returning,
        "ranking": ranking,
    }


def get_visits_from_user():
    print("Enter users separated by commas:")
    while True:
        raw = input()
        if raw.strip() != "" and any(ch.isalnum() for ch in raw):
            break
        print("Enter valid users (cannot be empty or only punctuation):")
    return raw.split(",")


def print_summary(summary):
    for key, value in summary.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    visits = get_visits_from_user()
    summary = summarize_visits(visits)
    print_summary(summary)
