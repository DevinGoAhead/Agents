from crew import Debate
import datetime


def run_crew():
    motion = input("请输入: ")  # 等待命令行输入

    inputs = {"motion": motion}

    try:
        Debate().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise RuntimeError(f"Error when run crew: {e}")


import sys


def train():
    inputs = {"motion": "人工智能将取代程序员", "current_year": str(datetime.date.year)}

    try:
        Debate().crew().train(
            inputs=inputs, n_iterations=int(sys.argv[0]), filename=sys.argv[1]
        )
    except Exception as e:
        raise RuntimeError(f"Error when train: {e}")


def replay():
    try:
        Debate().crew().replay(task_id=sys.argv[0])
    except Exception as e:
        raise RuntimeError(f"Error when replay: {e}")


def test():
    inputs = {"motion": "AI LLM", "current_year": str(datetime.date.year)}

    try:
        Debate().crew().test(
            n_iterations=int(sys.argv[0]), eval_llm=sys.argv[1], inputs=inputs
        )
    except Exception as e:
        raise RuntimeError(f"Error when test: {e}")


import json


def run_with_trigger():
    js = sys.argv[1]
    if len(js) < 2:
        raise RuntimeError(
            "No trigger payload provided. Please provide JSON payload as argument."
        )

    try:
        trigger_payload = json.loads(js)
    except json.JSONDecodeError as e:
        raise RuntimeError(f"Error when run_with_trigger{e}")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "motion": "",
        "current_year": "",
    }

    try:
        result = Debate().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise RuntimeError(
            f"An error occurred while running the crew with trigger: {e}"
        )


if __name__ == "main":
    run_crew()
