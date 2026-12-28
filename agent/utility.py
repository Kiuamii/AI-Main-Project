from environment.stations import BLENDTIME, COOKTIME

GIVEWAY = 1.00

# This table asks how crucial it is to complete certain subtask in a constant value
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
    "handover": 0.3,
    "handover_plate_empty": 0.30,
    "handover_meat_raw": 0.60,
    "handover_tomato_raw": 0.40,
    "handover_tomato_blended": 0.60,
    "handover_tomato_cooked": 0.70,
    "handover_meat_cooked": 0.70,
    "handover_plate_bread": 0.60,
    "handover_plate_soup": 0.90,
    "handover_plate_burger": 0.90,

    "take_tomato_raw": 0.35,
    "take_meat_raw": 0.50,
    "take_tomato_blended": 0.50,
    "take_plate_bread": 0.50,
    "take_tomato_cooked": 0.60,
    "take_meat_cooked": 0.60,
    "take_plate_soup": 0.80,
    "take_plate_burger": 0.80,    
    
    }

# Must pick values that are not too large or small. Pick too large, and chefs will abandon task
# that actually was doable. Pick too small, and chefs will continue with task that is impossible.
# ASK ISAK WHICH IS BETTER. I HAVE CHOSEN THE LATTER HERE
# This table is estimated time in ticks it takes to complete the WHOLE ORDER from specified subtask.
# All the cooking and blend times are imported so that these times change dynamically
URGENCY_TIME_TABLE = {
    "serve": 5,
    "plate_meat": 10,
    "plate_soup": 10,
    "trash": 0,
    "cook_tomato": 10 + COOKTIME,
    "cook_meat": 10 + COOKTIME,
    "plate_bread": 30, # ???
    "blend_tomato": 10 + BLENDTIME + COOKTIME,
    "put_plate": 30, # ???
    "stash": 0,

#FOR SPLIT MAP
    "handover": 0,
    "handover_plate_empty": 0,
    "handover_meat_raw": 15 + COOKTIME,
    "handover_tomato_raw": 15 + BLENDTIME + COOKTIME,
    "handover_tomato_blended": 15 + COOKTIME,
    "handover_tomato_cooked": 20,
    "handover_meat_cooked": 20,
    "handover_plate_bread": 40,
    "handover_plate_soup": 15,
    "handover_plate_burger": 15,

    "take_tomato_raw": 0,
    "take_meat_raw": 0,
    "take_tomato_blended": 0,
    "take_plate_bread": 0,
    "take_tomato_cooked": 0,
    "take_meat_cooked": 0,
    "take_plate_soup": 0,
    "take_plate_burger": 0,
    }

# This table asks which subtask belongs to which order
TASK_DISH = {
    "serve": "any",
    "plate_meat": "burger",
    "plate_soup": "soup",
    "trash": None,
    "cook_tomato": "soup",
    "cook_meat": "burger",
    "plate_bread": "burger",
    "blend_tomato": "soup",
    "put_plate": "any",
    "stash": None,

#FOR SPLIT MAP
    "handover": "any",
    "handover_plate_empty": "any",
    "handover_meat_raw": "burger",
    "handover_tomato_raw": "soup",
    "handover_tomato_blended": "soup",
    "handover_tomato_cooked": "soup",
    "handover_meat_cooked": "burger",
    "handover_plate_bread": "burger",
    "handover_plate_soup": "soup",
    "handover_plate_burger": "burger",

    "take_tomato_raw": "soup",
    "take_meat_raw": "burger",
    "take_tomato_blended": "soup",
    "take_plate_bread": "burger",
    "take_tomato_cooked": "soup",
    "take_meat_cooked": "burger",
    "take_plate_soup": "soup",
    "take_plate_burger": "burger",
    }

# RANDOM VALUES I CHOSE, just percieved importances of each factor
WEIGHTS = {
    "progress": 0.8,
    "urgency": 0.2
}

def progress_utility(task):
    score = PROGRESS_TABLE[task]
    return score

def urgency_utility(task, beliefs):
    if TASK_DISH[task] == None:
        return 0
    
    first_orders = {}
    for name, t_remaining in beliefs.orders:
        first_orders.setdefault(name, t_remaining)
    soup_order_time = first_orders.get("soup")
    burger_order_time = first_orders.get("burger")

    time_left = None
    if TASK_DISH[task] == "soup":
        if soup_order_time is not None:
            time_left = soup_order_time
    elif TASK_DISH[task] == "burger":
        if burger_order_time is not None:
            time_left = burger_order_time
    elif TASK_DISH[task] == "any":
        time_left = next(iter(first_orders.values()), None)
    else:
        return 0

    if time_left is None:
        return 0

    estimated_time = URGENCY_TIME_TABLE[task]
    score = estimated_time / (1 + time_left)

    if score > 1:
        return 0
    return score

# ADD MAYBE?
# def distance_utility(): 

def score_one_task(beliefs, task, weights):
    if task == "give_way":
        return GIVEWAY
    progress_score = progress_utility(task) * weights["progress"]
    urgency_score = urgency_utility(task, beliefs) * weights["urgency"]
    total_score = progress_score + urgency_score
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
    print(score_all_tasks(None, ["put_plate", "cook_meat", "serve", "give_way"], WEIGHTS))