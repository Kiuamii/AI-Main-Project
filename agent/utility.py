# Settings: weight fo each factor and progress value for each task name

IDLE = 1.00

PROGRESS_TABLE = {
    "serve": 0.90,
    "plate_meat": 0.70,
    "plate_soup": 0.70,
    "trash": 0.65,
    "cook_tomato": 0.60,
    "cook_meat": 0.60,
    "plate_bread": 0.40,
    "blend_tomato": 0.40,
    "put_plate": 0.30,
    "stash": 0.10,

#FOR SPLIT MAP
    "handover_plate_empty": 0.30,
    "handover_meat_raw": 0.60,
    "handover_tomato_raw": 0.40,
    "handover_tomato_blended": 0.60,
    "handover_tomato_cooked": 0.70,
    "handover_meat_cooked": 0.70,
    "handover_plate_bread": 0.60,
    "handover_plate_soup": 0.90,
    "handover_plate_burger": 0.90
    }

WEIGHTS = {
    "progress": 0.6
}
#dish of exists in desires

#one function per factor

def progress_utility(task):
    score = PROGRESS_TABLE[task]
    return score

# def urgency_utility():

# def distance_utility():

def score_one_task(beliefs, task, weights):
    if task == "idle":
        return IDLE
    progress_score = progress_utility(task) * weights["progress"]
    # urgency_score = urgency_utility(task) * WEIGHTS.get("urgency")
    total_score = progress_score # + urgency_score
    return total_score

def score_all_tasks(beliefs, tasks, weights):
    scores = {}
    for task in tasks:
        score = score_one_task(beliefs, task, weights)
        scores[task] = score
    return scores


#multiply all functions with weight and add them up to get score for one task
# do the same for all tasks in possible_tasks in desire. (DELIBERATION CALLS THIS TASK and picks between them!)

if __name__ == "__main__":
    print(score_all_tasks(None, ["put_plate", "cook_meat", "serve", "idle"], WEIGHTS))