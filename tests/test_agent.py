from agent.core import Agent


def test_default_name():
    agent = Agent()
    assert agent.name == "FinPilot"


def test_custom_name():
    agent = Agent("Test")
    assert agent.name == "Test"


def test_agent_run():
    agent = Agent()
    assert agent.run() == "FinPilot Agent is running."
