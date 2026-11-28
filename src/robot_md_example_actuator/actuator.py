"""robot-md-example-actuator — minimal example no-op actuator for robot-md-gateway."""

from __future__ import annotations

from pathlib import Path

from robot_md_gateway.actuator import Actuator, ActuatorOutcome


class RobotMdExampleActuatorActuator:
    """Implements the robot_md_gateway.actuator.Actuator Protocol.

    Example/cookbook fixture that moves no physical hardware. Declares empty
    ``motion_capabilities`` and ``stop_capabilities`` so ``robot-md-gateway``
    can arm cleanly alongside it, and returns ``outcome_kind="no_op"``.
    Replace the body of ``execute()`` and declare your real capabilities when
    adapting this package to hardware.
    """

    name = "robot-md-example-actuator"
    description = "Minimal example actuator that demonstrates the robot-md actuator package layout. Does not move physical hardware. See https://robotmd.dev/cookbook/ for usage."
    config_schema: dict = {
        # JSON Schema for keys read from bearers.yaml `actuator.config:`.
        # Example shape:
        # "type": "object",
        # "properties": {"output_dir": {"type": "string"}},
        # "required": [],
    }
    motion_capabilities: frozenset[str] = frozenset()
    stop_capabilities: frozenset[str] = frozenset()

    def execute(
        self,
        *,
        envelope: dict,
        manifest_path: Path,
        tier: str,
        config: dict,
    ) -> ActuatorOutcome:
        return ActuatorOutcome(
            success=True,
            outcome_kind="no_op",
            telemetry={
                "msg_id": (envelope or {}).get("msg_id"),
                "tool_name": (envelope or {}).get("tool_name"),
                "tier": tier,
            },
        )
