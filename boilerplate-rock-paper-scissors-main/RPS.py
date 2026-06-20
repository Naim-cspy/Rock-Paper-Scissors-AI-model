# The example function below keeps track of the opponent's history and plays whatever the opponent played two plays ago. It is not a very good player so you will need to change the code to pass the challenge.

def player(prev_play, opponent_history=[], play_order={}):
    # 1. Handle the very first round where prev_play is empty
    if not prev_play:
        opponent_history.clear()
        play_order.clear()
        return "R"  # Default first move

    # 2. Add the opponent's last move to the history
    opponent_history.append(prev_play)
    
    # We need a small history buffer before we can start tracking patterns
    n = 3 
    if len(opponent_history) <= n:
        return "R"

    # 3. Grab the last 'n' moves as our "current pattern"
    # (e.g., if history is ['R', 'P', 'R', 'S'], the last 3 are ['P', 'R', 'S'])
    last_n_steps = "".join(opponent_history[-(n+1):-1])
    latest_move = opponent_history[-1]

    # 4. Update our frequency dictionary
    potential_sequence = last_n_steps + latest_move
    if potential_sequence not in play_order:
        play_order[potential_sequence] = 0
    play_order[potential_sequence] += 1

    # 5. Look at what they are currently doing and predict the next move
    current_sequence = "".join(opponent_history[-n:])
    
    # Predict which move (R, P, or S) historically follows 'current_sequence' most often
    predictions = {
        "R": play_order.get(current_sequence + "R", 0),
        "P": play_order.get(current_sequence + "P", 0),
        "S": play_order.get(current_sequence + "S", 0),
    }
    
    # Find the move with the highest frequency count
    predicted_opponent_move = max(predictions, key=predictions.get)

    # 6. Counter their predicted move!
    ideal_response = {"R": "P", "P": "S", "S": "R"}
    return ideal_response[predicted_opponent_move]


