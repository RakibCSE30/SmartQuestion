def generate_question(topic: str, difficulty: str = "medium") -> str:
    """
    Generate a quiz question based on a topic.

    Args:
        topic (str): The subject area for the question.
        difficulty (str): Difficulty level - 'easy', 'medium', or 'hard'.

    Returns:
        str: A generated question string.
    """
    return f"[{difficulty.upper()}] What is an important concept in {topic}?"