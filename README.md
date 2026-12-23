# LLM Sentinel
### Automated LLM Prompt Injection Testing Framework

LLM Sentinel is a Python-based security testing framework designed to simulate and evaluate prompt injection vulnerabilities in controlled Large Language Model environments.

## Objectives

- Simulate direct prompt injection.
- Evaluate indirect prompt injection.
- Model multi-turn Crescendo-style attacks.
- Detect simulated system prompt leakage.
- Evaluate chatbot security controls.
- Generate machine-readable security reports.

## Architecture

The framework consists of:

1. Attack Simulation Engine
2. Controlled Target Chatbot
3. Security Evaluation Engine
4. Automated Test Runner
5. JSON Reporting Module

## Technologies

- Python 3.11+
- Pytest
- Git
- GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/IanTrevorBrian/sentinel.git
cd sentinel
```

Create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the security assessment:

```bash
python main.py
```

Run automated tests:

```bash
pytest -v
```

## Reports

The framework generates JSON reports in the reports directory.

## Security Scope

This project uses an intentionally simulated chatbot and test-only canary information. It is designed for controlled security research and authorized testing.

It does not target third-party commercial chatbots or attempt to access confidential production instructions.

## Future Development

- Integration with authorized LLM APIs.
- Semantic prompt injection detection.
- Advanced multi-turn testing.
- Indirect injection detection.
- HTML security dashboards.
- Attack success rate calculations.
- OWASP LLM vulnerability mapping.

## Author

Brian

## License

MIT License