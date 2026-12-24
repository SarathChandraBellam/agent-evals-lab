# Lab 2: Evaluate a booking agent

Back to [Chapter 8](../../chapters/08-tools-and-capstone.md) or the [book home](../../README.md).

This lab stands in for a voice call using structured turns and a fake calendar. It evaluates booking decisions, not speech recognition, accents, or turn-taking. No API keys, packages or live calendars.

From this directory:

```sh
python3 booking.py                              # 5/5 pass
python3 booking.py --variant regression --trace # 4/5 pass; exits 1
python3 -m unittest -v
```

The caller initially suggests 3 p.m., then confirms 4 p.m. The broken agent keeps the first suggestion and writes 3 p.m. Its reply honestly reports the row it wrote. The eval still fails: the booked time is wrong and the write lacks matching confirmation. Read the trace, calendar rows, and checks separately.

The other fixtures cover no confirmation, unavailable slots, repeat delivery of one confirmation, and a timeout after the booking has committed. The timeout case requires reconciliation, not a second write.

**Extend it:** Add a case where a caller confirms an unavailable time, then chooses and confirms an available alternative. Write the expected calendar row before changing the agent. A real voice-agent adaptation should send turns through the agent’s normal interface and add tests for speech and turn-taking separately.
