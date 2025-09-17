from opcua import Client

SERVER_URL = "opc.tcp://localhost:62640/IntegrationObjects/ServerSimulator"

def browse_nodes(node, level=0):
    """
    Recursively browse all nodes starting from the given node
    """
    indent = "  " * level
    print(f"{indent}{node.get_browse_name()} ({node.nodeid})")
    
    # Only browse children for the first few levels to avoid too much output
    if level < 3:
        try:
            for child in node.get_children():
                browse_nodes(child, level + 1)
        except:
            pass  # Some nodes might not be browsable

# Connect to server and browse
client = Client(SERVER_URL)
try:
    client.connect()
    print("Connected to server. Browsing nodes...")
    
    # Start browsing from the root node
    root = client.get_root_node()
    browse_nodes(root)
    
finally:
    client.disconnect()