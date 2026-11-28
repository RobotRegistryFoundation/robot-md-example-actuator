"""Protocol-conformance tests for robot-md-example-actuator."""

from __future__ import annotations

from robot_md_gateway.actuator import Actuator

from robot_md_example_actuator.actuator import RobotMdExampleActuatorActuator


def test_implements_actuator_protocol():
    instance = RobotMdExampleActuatorActuator()
    assert isinstance(instance, Actuator)


def test_metadata():
    instance = RobotMdExampleActuatorActuator()
    assert instance.name == "robot-md-example-actuator"
    assert instance.description
    assert isinstance(instance.config_schema, dict)


def test_declares_empty_motion_and_stop_capabilities():
    instance = RobotMdExampleActuatorActuator()
    assert instance.motion_capabilities == frozenset()
    assert instance.stop_capabilities == frozenset()


def test_execute_returns_no_op():
    from pathlib import Path
    from robot_md_gateway.actuator import ActuatorOutcome

    instance = RobotMdExampleActuatorActuator()
    outcome = instance.execute(
        envelope={"msg_id": "m-1", "tool_name": "status.report", "tool_args": {}},
        manifest_path=Path("ROBOT.md"),
        tier="read",
        config={},
    )
    assert isinstance(outcome, ActuatorOutcome)
    assert outcome.success is True
    assert outcome.outcome_kind == "no_op"
    assert outcome.telemetry["msg_id"] == "m-1"
