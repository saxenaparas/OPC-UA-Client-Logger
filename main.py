from opcua import Client
import pandas as pd
import time
import datetime
import config

def get_current_filename():
    return f"OPC_Log_{datetime.datetime.now().strftime('%Y-%m-%d_%H')}.csv"

client = Client(config.SERVER_URL)
current_file = get_current_filename()

try:
    client.connect()
    print("Connected to OPC UA Server")

    while True:
        now = datetime.datetime.now()
        epoch = int(time.time())
        values = []

        # Read all tags
        for tag in config.TAGS:
            node = client.get_node(tag)
            values.append(node.get_value())

        # Create data row
        new_row = {
            "Timestamp (24hr)": now.strftime("%Y-%m-%d %H:%M:%S"),
            "Timestamp (epoch)": epoch,
            **{f"Tag{i+1}": val for i, val in enumerate(values)}
        }

        # Save to CSV
        df = pd.DataFrame([new_row])
        df.to_csv(current_file, mode='a', header=not pd.io.common.file_exists(current_file), index=False)
        print(f"Logged: {new_row}")

        # Check if hour changed
        if get_current_filename() != current_file:
            current_file = get_current_filename()
            print(f"New file created: {current_file}")

        time.sleep(config.LOG_INTERVAL)

except Exception as e:
    print("Error:", e)
finally:
    client.disconnect()

    