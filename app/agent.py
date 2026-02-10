from app.sheets import read_sheet, update_pilot_status
from app.utils import dates_overlap

def handle_query(message: str):
    message = message.lower()

    pilots = read_sheet("pilot_roster")
    drones = read_sheet("drone_fleet")
    missions = read_sheet("missions")

    # 1. Available pilots query
    if "available pilots" in message:
        # available = pilots[pilots["status"] == "Available"]
        available = pilots[
            pilots["status"]
            .astype(str)
            .str.strip()
            .str.lower() == "available"
]
        return available[["name", "skills", "location"]].to_string(index=False)

    # 2. Update pilot status
    if "mark" in message and "on leave" in message:
        name = message.replace("mark", "").replace("on leave", "").strip()
        for i, row in pilots.iterrows():
            if row["name"].lower() == name:
                update_pilot_status(row["name"], "On Leave")
                return f"{row['name']} marked as On Leave."
        return "Pilot not found."

    # 3. Match pilot to mission
    if "assign" in message:
        conflicts = []
        for _, mission in missions.iterrows():
            for _, pilot in pilots.iterrows():
                if pilot["status"] != "Available":
                    continue
                if mission["required_skills"] not in pilot["skills"]:
                    continue
                if pilot["location"] != mission["location"]:
                    continue
                conflicts.append(
                    f"Suggested: {pilot['name']} → {mission['project_id']}"
                )
        return "\n".join(conflicts) or "No valid assignments found."

    # 4. Drone maintenance check
    if "maintenance" in message:
        maint = drones[drones["status"] == "Maintenance"]
        return maint[["drone_id", "model", "location"]].to_string(index=False)

    # 5. Conflict detection
    if "conflict" in message:
        warnings = []
        for _, mission in missions.iterrows():
            assigned = pilots[pilots["current_assignment"] == mission["project_id"]]
            if len(assigned) > 1:
                warnings.append(
                    f"Double booking detected in {mission['project_id']}"
                )
        return "\n".join(warnings) or "No conflicts detected."

    # 6. Urgent reassignment
    if "urgent" in message:
        high = missions[missions["priority"] == "High"]
        for _, m in high.iterrows():
            return (
                f"High priority mission {m['project_id']} detected.\n"
                "Suggestion: Reassign from a lower priority mission.\n"
                "Approval required."
            )

    return "Sorry, I couldn’t understand the request."
