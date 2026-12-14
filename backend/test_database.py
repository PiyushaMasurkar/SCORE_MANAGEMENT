
from backend.database import SessionLocal
from backend.models import Team, Checkpoint


# Open a database session
db = SessionLocal()

try:
    # Create two sample teams if they do not already exist
    team_names = ["Team Alpha", "Team Bravo"]

    for name in team_names:

        team = db.query(Team).filter(
            Team.team_name == name
        ).first()

        if team is None:
            team = Team(team_name=name)
            db.add(team)
            db.commit()
            db.refresh(team)

            print(f"{name} registered successfully!")

        else:
            print(f"{name} already exists.")

        # Create five checkpoint records for this team
        for number in range(1, 6):

            checkpoint = db.query(Checkpoint).filter(
                Checkpoint.team_id == team.team_id,
                Checkpoint.checkpoint_number == number
            ).first()

            if checkpoint is None:
                checkpoint = Checkpoint(
                    team_id=team.team_id,
                    checkpoint_number=number,
                    is_completed=False
                )

                db.add(checkpoint)

        db.commit()

        print(f"Five checkpoints verified for {name}.")

    # Retrieve all teams
    print("\n========== REGISTERED TEAMS ==========")

    teams = db.query(Team).all()

    for team in teams:
        print(
            f"ID: {team.team_id} | "
            f"Name: {team.team_name} | "
            f"Active: {team.is_active}"
        )

    # Retrieve all checkpoints
    print("\n========== CHECKPOINT RECORDS ==========")

    checkpoints = db.query(Checkpoint).all()

    for checkpoint in checkpoints:
        print(
            f"Team ID: {checkpoint.team_id} | "
            f"Checkpoint: {checkpoint.checkpoint_number} | "
            f"Completed: {checkpoint.is_completed}"
        )

finally:
    db.close()
