import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

SERVER_URL = os.getenv('OPC_SERVER_URL', 'opc.tcp://localhost:62640/IntegrationObjects/ServerSimulator')
LOG_INTERVAL = int(os.getenv('LOG_INTERVAL', '60'))

# Tag configuration with environment variable fallback
TAGS_STRING = os.getenv('OPC_TAGS', '')
if TAGS_STRING:
    # Parse tags from environment variable
    TAGS = [tag.strip() for tag in TAGS_STRING.split(',')]
else:
    # Default tags if not specified in environment
    TAGS = [
        "ns=2;s=Tag1",
        "ns=2;s=Tag2", 
        "ns=2;s=Tag3",
        "ns=2;s=Tag4",
        "ns=2;s=Tag5",
        "ns=2;s=Tag6",
        "ns=2;s=Tag7",
        "ns=2;s=Tag8",
        "ns=2;s=Tag9",
        "ns=2;s=Tag10"
    ]

print(f"Configured to monitor {len(TAGS)} tags: {TAGS}")