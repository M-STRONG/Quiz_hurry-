def find_missing_ranges(frames: list[int]) -> dict:
    if not frames:
        return {"gaps": [], "longest_gap": None, "missing_count": 0}

    max_frame = 0
    for f in frames:
        if f > max_frame:
            max_frame = f

    presence = [False] * (max_frame + 1)
    for f in frames:
        if f <= max_frame:
            presence[f] = True

    gaps = []
    missing_count = 0
    i = 1
    while i <= max_frame:
        if not presence[i]:
            start = i
            while i <= max_frame and not presence[i]:
                i += 1
            end = i - 1
            gaps.append([start, end])
            missing_count += (end - start + 1)
        i += 1

    longest_gap = None
    max_length = 0
    for g in gaps:
        length = g[1] - g[0] + 1
        if length > max_length:
            max_length = length
            longest_gap = g

    return {
        "gaps": gaps,
        "longest_gap": longest_gap,
        "missing_count": missing_count
    }


frames = [1, 2, 3, 5, 6, 10, 11, 16]
print(find_missing_ranges(frames))