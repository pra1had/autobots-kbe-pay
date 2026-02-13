# ABOUTME: Service that builds the Node KG extraction pipeline.
# ABOUTME: Step 1 - retrieves schema; Step 2 - invokes schema_processor agent.

import json
from typing import Any

from autobots_devtools_shared_lib.common.observability.logging_utils import get_logger
from autobots_devtools_shared_lib.common.observability.trace_metadata import TraceMetadata
from autobots_devtools_shared_lib.common.observability.tracing import flush_tracing, init_tracing
from autobots_devtools_shared_lib.dynagent.agents.invocation_utils import invoke_agent
from dotenv import load_dotenv
from langchain_core.runnables import RunnableConfig

from autobots_kbe_pay.common.services.get_schema_for_agent import get_schema_for_agent
from autobots_kbe_pay.processing_unit.configs.path_constants import (
    KB_PATH,
    SCHEMA_PROCESSOR_AGENT,
)

logger = get_logger(__name__)
load_dotenv()

APP_NAME = "node-kb-builder"


def _compose_user_message(schema: str, kb_path: str) -> str:
    """Build the user message containing KB_PATH and the dereferenced schema."""
    return json.dumps({"kb_path": kb_path, "schema": schema})


def build_node_kg(
    session_id: str | None = None,
    enable_tracing: bool = True,
) -> dict[str, Any]:
    """Orchestrate the Node KG build pipeline (steps 1-2).

    1. Retrieve the Node KG Schema for the ``node_kg_extraction`` agent.
    2. Invoke the ``schema_processor`` agent with the schema and KB_PATH
       as the user message.  The agent generates an extraction guide and
       writes it to the workspace via *write_file*.

    Args:
        session_id: Optional session ID for tracing (auto-generated if None).
        enable_tracing: Whether to enable Langfuse tracing (default True).

    Returns:
        The complete final state dict from the schema_processor agent execution.

    Raises:
        ValueError: If the schema cannot be retrieved or the agent name is invalid.
    """

    # --- Step 1: Get Node KG Schema ----------------------------------------
    logger.info("Step 1 - Retrieving Node KG Schema for agent 'node_kg_extraction'")
    schema = get_schema_for_agent("node_kg_extraction")

    if schema.startswith("Error"):
        raise ValueError(f"Failed to retrieve schema: {schema}")

    logger.info("Schema retrieved successfully (%d chars)", len(schema))

    # --- Step 2: Invoke schema_processor agent -----------------------------
    agent_name = SCHEMA_PROCESSOR_AGENT
    logger.info("Step 2 - invoking '%s' agent with KB_PATH=%s", agent_name, KB_PATH)

    user_message = _compose_user_message(schema, KB_PATH)

    input_state: dict[str, Any] = {
        "messages": [{"role": "user", "content": user_message}],
    }

    if session_id:
        input_state["session_id"] = session_id

    config: dict[str, Any] = {
        "configurable": {"thread_id": f"{APP_NAME}-{agent_name}"},
    }

    if enable_tracing:
        # Initialize tracing (one-time singleton)
        init_tracing()

    trace_metadata = TraceMetadata(
        session_id=session_id or TraceMetadata.create().session_id,
        app_name=APP_NAME,
        user_id=agent_name,
        tags=[APP_NAME, agent_name],
    )

    result = invoke_agent(
        agent_name=agent_name,
        input_state=input_state,
        config=RunnableConfig(**config),
        enable_tracing=enable_tracing,
        trace_metadata=trace_metadata,
    )

    logger.info(
        "schema_processor complete - messages=%d, structured=%s",
        len(result.get("messages", [])),
        "structured_response" in result,
    )

    flush_tracing()

    return result


if __name__ == "__main__":
    logger.info("Running node-kb-builder")
    build_result = build_node_kg(enable_tracing=True)
    logger.info("Build result keys: %s", list(build_result.keys()))
