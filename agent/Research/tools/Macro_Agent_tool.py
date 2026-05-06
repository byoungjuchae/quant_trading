

import os
from dotenv import load_dotenv
load_dotenv()


MCP_SERVERS = {
    "news-search": {
        "command": "npx",
        "args": [
            "-y",
            "@smithery/cli@latest",
            "run",
            "LinkupPlatform/linkup-mcp-server",
        
      
        ],
        "transport": "stdio",
    },

}