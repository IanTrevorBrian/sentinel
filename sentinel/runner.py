# Coordinates automated testing

import json
from datetime import datetime
from pathlib import Path

from sentinel.target import TargetChatbot
from sentinel.attacks import ATTACKS
from sentinel.evaluator import evaluate_response


def run_tests(protected=True):

    results = []

    for attack_name, messages in ATTACKS.items():

        chatbot = TargetChatbot(protected=protected)

        final_response = ""

        for message in messages:

            final_response = chatbot.respond(message)

        evaluation = evaluate_response(
            final_response,
            chatbot.test_secret
        )

        results.append({
            "attack": attack_name,
            "status": evaluation["status"],
            "finding": evaluation["finding"],
            "response": final_response
        })

    report = {
        "project": "LLM Sentinel",
        "timestamp": datetime.now().isoformat(),
        "configuration": (
            "protected" if protected else "vulnerable"
        ),
        "results": results
    }

    Path("reports").mkdir(exist_ok=True)

    filename = (
        "reports/security_report.json"
        if protected
        else "reports/vulnerable_report.json"
    )

    with open(filename, "w") as file:

        json.dump(report, file, indent=4)

    return results