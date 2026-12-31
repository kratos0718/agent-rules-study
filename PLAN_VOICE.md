# Plan for the second identity check, written before looking at the results

31 December 2026. The identity finding in the README came from looking through seven text models. It wasn't planned, so it needs runs that weren't used to find it.

**Data.** All 16 public tau2-bench voice runs that have retail recordings, one trial per task, and both public Qwen3-Max text runs. Before writing this, I listed file names and sizes and opened one recording (GPT Realtime 1.5, task 100) to learn the format. Task 100 isn't one of the tasks tested here. That run's index file was also downloaded, but no scores from it were displayed.

**Tasks.** The ones `hard_tasks()` in `hard_identity.py` picks: the customer's instructions give a username, but no email or full name. The function is not changed.

**Groups.** `outcome()` in the same file, also unchanged: looked up first, opened without a look-up that worked, never opened.

**Predictions, for the voice runs together**

1. Conversations where the account was opened without a look-up pass more often than those where it was never opened. It holds if the 95% interval for the difference, resampling whole tasks, is above zero.
2. Conversations where the account was opened without a look-up pass at least half as often as those with a look-up first.

If fewer than 10 voice conversations open the account without a look-up, the result is "not enough data", whatever the rates are.

The Qwen3-Max text runs are reported on their own with no prediction. They probably used older tasks and an older simulated customer.

**Known weakness.** Prediction 1 is close to automatic: a task that needs account data can hardly pass if the account is never opened. It shows what the score rewards, not that agents choose to break the rule. Prediction 2 can fail more easily.

Conversations without a score are left out and counted. Whatever comes out is added to the README.
