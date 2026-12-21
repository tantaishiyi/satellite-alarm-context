"""Synthetic example. All timestamps are seconds from an arbitrary origin."""
COMMANDS = {"heater_on": [10, 50, 90]}
ALARMS = [(12, "temperature"), (13, "voltage"), (50, "temperature"),
          (78, "temperature"), (94, "temperature"), (95, "temperature")]
EXPECTED = {"temperature": "heater_on"}


def classify(alarms, commands, shift=0, window=4):
    """Keep every alarm. Match the most recent relevant command in [0, window]."""
    for time, channel in alarms:
        command = EXPECTED.get(channel)
        previous = [t + shift for t in commands.get(command, [])
                    if 0 <= time - (t + shift) <= window]
        if previous:
            yield time, channel, "command-associated", time - max(previous)
        else:
            yield time, channel, "review", None


if __name__ == "__main__":
    for offset in (0, 15):
        rows = list(classify(ALARMS, COMMANDS, offset))
        print(f"Command shift: {offset:+d} s")
        for time, channel, label, lag in rows:
            print(f"{time:3} s  {channel:12} {label:20} lag={lag}")
        print("Associated:", sum(row[3] is not None for row in rows), "/", len(rows))
