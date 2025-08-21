import re
from src.evaluator import evaluate_quiz

def test_quiz_quality():
    """
    Test if the quiz generator produces high-quality quizzes.
    Fails if the score is below 7/10.
    """
    # Run evaluation for Physics
    evaluation_result = evaluate_quiz("Physics", num_questions=5)

    # Extract numeric score using regex
    match = re.search(r"(\d+)/10", evaluation_result)
    assert match, "No score found in evaluator output."

    score = int(match.group(1))

    # Set minimum quality threshold
    assert score >= 7, f"Quiz quality too low! Got {score}/10"
