def merge_action_segments(timeline, segment_seconds=2):
    merged = []
    active = {}

    for segment in timeline:
        start = segment["time_sec"]
        end = start + segment_seconds

        for action in segment["actions"]:
            if action not in active:
                active[action] = {
                    "action": action,
                    "start_sec": start,
                    "end_sec": end,
                    "risk": segment["risk"],
                    "evidence": list(segment.get("evidence", []))
                }
            else:
                active[action]["end_sec"] = end
                active[action]["risk"] += segment["risk"]

                # accumulate unique evidence
                for ev in segment.get("evidence", []):
                    if ev not in active[action]["evidence"]:
                        active[action]["evidence"].append(ev)

        # Close actions not present in this segment
        to_close = []
        for action in list(active.keys()):
            if action not in segment["actions"]:
                merged.append(active[action])
                to_close.append(action)

        for action in to_close:
            del active[action]

    # Close remaining open actions
    merged.extend(active.values())
    return merged