name = input("Enter your real name, Agent: ")
gadget = input("Enter your favourite gadget")
agent_number = 7
speed = 9.5
mission_count = 12
height = 1.65
is_active = True
print("name:", name, "→type", type(name))
print("Gadget:", gadget, "→type", type(gadget))
print("agent number:", agent_number, "→type", type(agent_number))
print("Speed:", speed, "→type", type(speed))
print("no. of missions:", mission_count, "→type", type(mission_count))
print("Height:", height, "→type", type(height))
print("Status:", is_active, "→type", type(is_active))
agent_number_txt = str(agent_number)
speed_txt = str(speed)
mission_count_txt = str(mission_count)
height_txt = str(height)
status_txt = str(is_active)
print("Agent number as text:", agent_number_txt, "→ type:" , type(agent_number_txt))
print("no. of missions as text:", mission_count_txt, "→ type:" , type(mission_count_txt))
print("speed as text:", speed_txt, "→ type:" , type(speed))
print("status as text:", status_txt, "→ type:" , type(status_txt))
print("height as text:", height_txt, "→ type:" , type(height_txt))