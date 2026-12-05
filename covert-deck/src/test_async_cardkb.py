# requires cardkb to be set up as an uinput device and listening

import asyncio

from evdev import InputDevice, categorize, ecodes

dev = InputDevice('/dev/input/event4') # will be different if multiple input devices are plugged in

async def main(dev):
    async for ev in dev.async_read_loop():
          #print(repr(ev))
          print(categorize(ev))

asyncio.run(main(dev))
