"""Runner workspace for ariaxhan/model-familiarity-engine (interface: nexus-office runner/workspace.py)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NAME = 'model-familiarity-engine'
TITLE = 'Model Familiarity Engine'
REPOS = ('ariaxhan/model-familiarity-engine',)
INTAKE = ['ariaxhan/model-familiarity-engine']
LANES = 2
PROMPT = ('model-familiarity-engine: open evaluation engine for measuring how language models behave on replayed, known-outcome work. Tests whether a model converges under correction, holds state across turns, switches layers after a failed hypothesis, seeks live evidence, and uses a five-dimension evaluator. Read README.md first. No em dashes.')


def checkout(repo):
    return ROOT


def prompt(task, body):
    return PROMPT
