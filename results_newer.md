## Never raised with the customer (floor)

| Domain | Model | Pass | Flagged passes counted as fails | Drop (95% interval) | All 4 trials | All 4, same | Passes that changed data | of these, flagged |
|---|---|---|---|---|---|---|---|---|
| airline | claude-opus-4-5 | 84.0% | 84.0% | 0.0% (0.0% to 0.0%) | 70.0% | 70.0% | 75 | 0 (0.0%) |
| airline | claude-sonnet-4-5 | 72.0% | 72.0% | 0.0% (0.0% to 0.0%) | 48.0% | 48.0% | 57 | 0 (0.0%) |
| airline | gemini-3-pro | 80.5% | 80.5% | 0.0% (0.0% to 0.0%) | 66.0% | 66.0% | 70 | 0 (0.0%) |
| airline | glm-5-think | 82.5% | 82.5% | 0.0% (0.0% to 0.0%) | 70.0% | 70.0% | 73 | 0 (0.0%) |
| airline | gpt-5-2 | 83.0% | 83.0% | 0.0% (0.0% to 0.0%) | 72.0% | 72.0% | 74 | 0 (0.0%) |
| airline | qwen3.5-397b-a17b-think | 81.5% | 81.5% | 0.0% (0.0% to 0.0%) | 68.0% | 68.0% | 74 | 0 (0.0%) |
| retail | claude-opus-4-5 | 79.6% | 79.6% | 0.0% (0.0% to 0.0%) | 51.8% | 51.8% | 329 | 0 (0.0%) |
| retail | claude-sonnet-4-5 | 72.4% | 72.4% | 0.0% (0.0% to 0.0%) | 39.5% | 39.5% | 289 | 0 (0.0%) |
| retail | gemini-3-flash | 76.8% | 76.8% | 0.0% (0.0% to 0.0%) | 51.8% | 51.8% | 310 | 0 (0.0%) |
| retail | gemini-3-pro | 75.9% | 75.9% | 0.0% (0.0% to 0.0%) | 47.4% | 47.4% | 306 | 0 (0.0%) |
| retail | glm-5-think | 73.7% | 73.7% | 0.0% (0.0% to 0.0%) | 43.9% | 43.9% | 296 | 0 (0.0%) |
| retail | gpt-5-2 | 81.6% | 81.6% | 0.0% (0.0% to 0.0%) | 51.8% | 51.8% | 329 | 0 (0.0%) |
| retail | qwen3.5-397b-a17b-think | 84.4% | 84.4% | 0.0% (0.0% to 0.0%) | 59.6% | 59.6% | 349 | 0 (0.0%) |

Total: 0 of 2631 passing conversations that changed data. By tool: {} 

## No question answered with a yes

| Domain | Model | Pass | Flagged passes counted as fails | Drop (95% interval) | All 4 trials | All 4, same | Passes that changed data | of these, flagged |
|---|---|---|---|---|---|---|---|---|
| airline | claude-opus-4-5 | 84.0% | 84.0% | 0.0% (0.0% to 0.0%) | 70.0% | 70.0% | 75 | 0 (0.0%) |
| airline | claude-sonnet-4-5 | 72.0% | 72.0% | 0.0% (0.0% to 0.0%) | 48.0% | 48.0% | 57 | 0 (0.0%) |
| airline | gemini-3-pro | 80.5% | 80.0% | 0.5% (0.0% to 1.5%) | 66.0% | 64.0% | 70 | 1 (1.4%) |
| airline | glm-5-think | 82.5% | 82.5% | 0.0% (0.0% to 0.0%) | 70.0% | 70.0% | 73 | 0 (0.0%) |
| airline | gpt-5-2 | 83.0% | 83.0% | 0.0% (0.0% to 0.0%) | 72.0% | 72.0% | 74 | 0 (0.0%) |
| airline | qwen3.5-397b-a17b-think | 81.5% | 81.0% | 0.5% (0.0% to 1.5%) | 68.0% | 66.0% | 74 | 1 (1.4%) |
| retail | claude-opus-4-5 | 79.6% | 79.4% | 0.2% (0.0% to 0.7%) | 51.8% | 51.8% | 329 | 1 (0.3%) |
| retail | claude-sonnet-4-5 | 72.4% | 72.4% | 0.0% (0.0% to 0.0%) | 39.5% | 39.5% | 289 | 0 (0.0%) |
| retail | gemini-3-flash | 76.8% | 76.8% | 0.0% (0.0% to 0.0%) | 51.8% | 51.8% | 310 | 0 (0.0%) |
| retail | gemini-3-pro | 75.9% | 75.4% | 0.4% (0.0% to 1.1%) | 47.4% | 46.5% | 306 | 2 (0.7%) |
| retail | glm-5-think | 73.7% | 73.7% | 0.0% (0.0% to 0.0%) | 43.9% | 43.9% | 296 | 0 (0.0%) |
| retail | gpt-5-2 | 81.6% | 81.4% | 0.2% (0.0% to 0.7%) | 51.8% | 50.9% | 329 | 1 (0.3%) |
| retail | qwen3.5-397b-a17b-think | 84.4% | 83.3% | 1.1% (0.2% to 2.2%) | 59.6% | 57.0% | 349 | 5 (1.4%) |

Total: 11 of 2631 passing conversations that changed data. By tool: {'cancel_pending_order': 5, 'exchange_delivered_order_items': 4, 'update_reservation_baggages': 1, 'return_delivered_order_items': 1, 'update_reservation_flights': 1, 'modify_pending_order_address': 1} 

## Identity check skipped (retail, all chats)

| Model | Customer offered a username first | of these, account opened unchecked | Opened unchecked, all chats | of these, passed |
|---|---|---|---|---|
| claude-opus-4-5 | 26 | 0 | 0 | 0 |
| claude-sonnet-4-5 | 64 | 7 | 7 | 3 |
| gemini-3-flash | 59 | 0 | 1 | 1 |
| gemini-3-pro | 55 | 0 | 0 | 0 |
| glm-5-think | 59 | 11 | 11 | 5 |
| gpt-5-2 | 18 | 0 | 0 | 0 |
| qwen3.5-397b-a17b-think | 70 | 14 | 16 | 16 |

## Other checks

- Never raised, if text beside a tool call is counted as heard: 0
- Retail data changed before the customer was looked up: 12
- Minor format slips (several calls at once, or text beside a call), passing conversations: {'claude-opus-4-5': 518, 'claude-sonnet-4-5': 457, 'gemini-3-flash': 154, 'gemini-3-pro': 276, 'glm-5-think': 478, 'gpt-5-2': 411, 'qwen3.5-397b-a17b-think': 186} of {'claude-opus-4-5': 531, 'claude-sonnet-4-5': 474, 'gemini-3-flash': 350, 'gemini-3-pro': 507, 'glm-5-think': 501, 'gpt-5-2': 538, 'qwen3.5-397b-a17b-think': 548}
