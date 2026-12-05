import logging
import time
import meshtastic
import meshtastic.tcp_interface
from pubsub import pub

# create a basic logging config for console
logging.basicConfig(
    level='INFO',
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(),  # Log to console
    ]
)

def on_receive_longfast(packet, interface): # called when a packet arrives
    global interface_longfast
    interface = interface_longfast
    if packet.get('decoded', {}).get('portnum') == "TEXT_MESSAGE_APP":
        logging.info(f"LongFast Received: {packet.get('decoded', {}).get('text')}")

def on_receive_shortfast(packet, interface): # called when a packet arrives
    global interface_shortfast
    interface = interface_shortfast
    if packet.get('decoded', {}).get('portnum') == "TEXT_MESSAGE_APP":
        logging.info(f"ShortFast Received: {packet.get('decoded', {}).get('text')}")

def on_connection(interface, topic=pub.AUTO_TOPIC): # called when we (re)connect to the radio
    global my_node_info
    my_node_info = interface.getMyNodeInfo()
    battery_level = my_node_info.get('deviceMetrics',{}).get('batteryLevel', 'unknown')
    long_name = my_node_info.get('user', {}).get('longName', 'Unknown')
    id = my_node_info.get('user', {}).get('id', 'Unknown')
    logging.info(f"Connected to {long_name} (ID: {id}), Battery Level: {battery_level}%")

# By default will try to find a meshtastic device, otherwise provide a device path like /dev/ttyUSB0
interface_longfast = meshtastic.tcp_interface.TCPInterface(hostname="frankenode-msh")
interface_shortfast = meshtastic.tcp_interface.TCPInterface(hostname="vehsmol-msh")

pub.subscribe(on_receive_longfast, "meshtastic.receive")
pub.subscribe(on_receive_shortfast, "meshtastic.receive")
pub.subscribe(on_connection, "meshtastic.connection.established")


while True:
    try:
        time.sleep(1)
    except KeyboardInterrupt:
        interface_longfast.close()
        interface_shortfast.close()
        break