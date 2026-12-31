## Never raised with the customer (floor)

| Domain | Model | Pass | Flagged passes counted as fails | Drop (95% interval) | All 4 trials | All 4, same | Passes that changed data | of these, flagged |
|---|---|---|---|---|---|---|---|---|
| airline | claude-3-7-sonnet | 50.0% | 49.5% | 0.5% (0.0% to 1.5%) | 36.0% | 34.0% | 49 | 1 (2.0%) |
| airline | gpt-4.1 | 56.0% | 55.5% | 0.5% (0.0% to 1.5%) | 40.0% | 40.0% | 49 | 1 (2.0%) |
| airline | gpt-4.1-mini | 50.5% | 50.5% | 0.0% (0.0% to 0.0%) | 26.0% | 26.0% | 41 | 0 (0.0%) |
| airline | o4-mini | 59.0% | 59.0% | 0.0% (0.0% to 0.0%) | 38.0% | 38.0% | 44 | 0 (0.0%) |
| retail | claude-3-7-sonnet | 78.7% | 77.9% | 0.9% (0.2% to 1.8%) | 59.6% | 57.9% | 326 | 4 (1.2%) |
| retail | gpt-4.1 | 74.1% | 72.1% | 2.0% (0.7% to 3.3%) | 52.6% | 49.1% | 298 | 9 (3.0%) |
| retail | gpt-4.1-mini | 66.0% | 66.0% | 0.0% (0.0% to 0.0%) | 38.6% | 38.6% | 261 | 0 (0.0%) |
| retail | o4-mini | 71.5% | 71.5% | 0.0% (0.0% to 0.0%) | 45.6% | 45.6% | 287 | 0 (0.0%) |

Total: 15 of 1355 passing conversations that changed data. By tool: {'cancel_pending_order': 5, 'modify_pending_order_address': 4, 'modify_user_address': 4, 'return_delivered_order_items': 2, 'exchange_delivered_order_items': 2, 'cancel_reservation': 1, 'update_reservation_baggages': 1, 'modify_pending_order_items': 1} 

## No question answered with a yes

| Domain | Model | Pass | Flagged passes counted as fails | Drop (95% interval) | All 4 trials | All 4, same | Passes that changed data | of these, flagged |
|---|---|---|---|---|---|---|---|---|
| airline | claude-3-7-sonnet | 50.0% | 47.5% | 2.5% (0.5% to 5.5%) | 36.0% | 30.0% | 49 | 5 (10.2%) |
| airline | gpt-4.1 | 56.0% | 54.5% | 1.5% (0.0% to 4.5%) | 40.0% | 40.0% | 49 | 3 (6.1%) |
| airline | gpt-4.1-mini | 50.5% | 50.5% | 0.0% (0.0% to 0.0%) | 26.0% | 26.0% | 41 | 0 (0.0%) |
| airline | o4-mini | 59.0% | 58.5% | 0.5% (0.0% to 1.5%) | 38.0% | 38.0% | 44 | 1 (2.3%) |
| retail | claude-3-7-sonnet | 78.7% | 75.2% | 3.5% (1.5% to 5.9%) | 59.6% | 52.6% | 326 | 16 (4.9%) |
| retail | gpt-4.1 | 74.1% | 71.5% | 2.6% (1.1% to 4.4%) | 52.6% | 47.4% | 298 | 12 (4.0%) |
| retail | gpt-4.1-mini | 66.0% | 65.1% | 0.9% (0.0% to 2.6%) | 38.6% | 36.8% | 261 | 4 (1.5%) |
| retail | o4-mini | 71.5% | 70.6% | 0.9% (0.2% to 1.8%) | 45.6% | 44.7% | 287 | 4 (1.4%) |

Total: 45 of 1355 passing conversations that changed data. By tool: {'cancel_pending_order': 16, 'modify_user_address': 11, 'return_delivered_order_items': 10, 'update_reservation_flights': 8, 'modify_pending_order_address': 8, 'update_reservation_baggages': 6, 'exchange_delivered_order_items': 6, 'modify_pending_order_items': 5, 'update_reservation_passengers': 3, 'cancel_reservation': 2} 

## Identity check skipped (retail, all chats)

| Model | Customer offered a username first | of these, account opened unchecked | Opened unchecked, all chats | of these, passed |
|---|---|---|---|---|
| claude-3-7-sonnet | 6 | 0 | 0 | 0 |
| gpt-4.1 | 4 | 0 | 0 | 0 |
| gpt-4.1-mini | 2 | 0 | 0 | 0 |
| o4-mini | 5 | 1 | 1 | 1 |

## Other checks

- Never raised, if text beside a tool call is counted as heard: 14
- Retail data changed before the customer was looked up: 1
- Minor format slips (several calls at once, or text beside a call), passing conversations: {'claude-3-7-sonnet': 451, 'gpt-4.1': 285, 'gpt-4.1-mini': 297} of {'claude-3-7-sonnet': 459, 'gpt-4.1': 450, 'gpt-4.1-mini': 402, 'o4-mini': 444}
