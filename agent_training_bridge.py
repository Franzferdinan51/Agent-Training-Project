import json
import os
import time

def check_for_reward(message_content):
    # Primitive sentiment reward mapping
    positive = ["love", "perfect", "good", "great", "awesome", "yes"]
    negative = ["don't", "not", "bad", "wrong", "fix", "failed"]
    
    content_lower = message_content.lower()
    if any(word in content_lower for word in positive):
        return 1.0
    if any(word in content_lower for word in negative):
        return -1.0
    return 0.0

def mock_lightning_emit(span_type, data, reward=0.0):
    # This will be replaced by actual agl.emit calls
    log_entry = {
        "timestamp": time.time(),
        "type": span_type,
        "data": data,
        "reward": reward
    }
    with open("agent_lightning_spans.jsonl", "a") as f:
        f.write(json.dumps(log_entry) + "\n")

if __name__ == "__main__":
    # Example: User said "perfect i love it"
    reward = check_for_reward("perfect i love it")
    mock_lightning_emit("interaction", {"task": "mountain_carving_v5"}, reward=reward)
    print(f"Logged span with reward: {reward}")
