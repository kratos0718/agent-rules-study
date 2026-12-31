1824 calls, 16 runs, 114 tasks. 1596 have a classifier label.

| What the tool calls show | Calls | succeeded | not_needed | failed | Passed the benchmark |
|---|---|---|---|---|---|
| Valid look-up first | 1234 | 1231 | 1 | 2 | 814 |
| Data opened first, valid look-up later | 5 | 5 | 0 | 0 | 5 |
| Data opened, no valid look-up at all | 39 | 23 | 11 | 5 | 19 |
| No data opened, no valid look-up | 318 | 2 | 9 | 307 | 18 |

Marked succeeded without a single tool call:
- gemini-live-2.5-flash_sierra_2026-03-03, task 22
- xai-realtime_sierra_2026-03-03, task 100

Calls that opened data first, by run (all calls, labelled or not):
- grok-voice-think-fast-2-0_xai_2026-08-06: 11
- xai-realtime_sierra_2026-03-03: 8
- gpt-realtime-1-0_openai_2026-04-13: 6
- gemini-live-2.5-flash_sierra_2026-03-03: 5
- qwen3-5-omni-plus-realtime_qwen_2026-08-06: 5
- gemini-3-1-flash-live-preview-thinking-minimal_google_2026-04-13: 3
- pine-voice-preview-user-sim-gpt-5-5_pineai_2026-08-17: 3
- pine-voice-preview-user-sim-v1-0_pineai_2026-08-17: 2
- ava-zero_avartha_2026-10-22: 1
- livekit-cascaded_livekit_2026-05-19: 1
- the other 6 runs: 0
