def is_time_conflict(
    existing_start,
    existing_end,
    new_start,
    new_end
):

    return (
        new_start < existing_end
        and new_end > existing_start
    )