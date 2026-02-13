# Objective

Create a new service `node-kb-builder.py` that will enable extraction of Node KG.

Location: `src/autobots_kbe_pay/processing_unit/services`

# Steps

The service will execute the following steps:

1. Get Node KG Schema:
   * Needs to read the Node KG Schema so we can convert it into Prompt
   * Use the existing service `src/kbe_pay/common/services/get_schema_for_agent.py` method: `get_schema_for_agent`
   * This will retrieve `node-kg-schema`
2. `node-kg-schema` to prompt conversion
   * Needs to convert the `node-kg-schema` into `node-kg-schema-prompt`
   * Create a new function similar to `call_invoke_agent_sync` of `src/kbe_pay/common/services/call_invoke_agent.py`
     * with Agent name = `schema-processor`
   * Call `write_file_tool` to write this output

# Dynagent Tools:

- File ops
  ```python
  from autobots_devtools_shared_lib.common.utils.fserver_client_utils import (
    read_file,
    write_file,
    list_files
    )
  ```
