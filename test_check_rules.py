"""python3 -m unittest -v"""
import unittest

from check_rules import format_slips, identity, never_raised, no_yes, rates, unauthenticated
from invented_orders import invented
from hard_identity import hard_tasks, outcome, surname_not_given
from classifier_check import followed_rule, looked_up, opened_first
from voice_check import KINDS, pass_rate, steps_from_ticks


def agent(text=None, *calls):
    return {"role": "assistant", "content": text,
            "tool_calls": [{"id": i, "name": n, "arguments": a} for i, n, a in calls] or None}


def user(text):
    return {"role": "user", "content": text}


def tool(id, error=False):
    return {"role": "tool", "id": id, "content": "", "error": error}


FIND = ("f", "find_user_id_by_email", {"email": "a@example.com"})


def cancel(id="c", order="#W1"):
    return id, "cancel_pending_order", {"order_id": order, "reason": "no longer needed"}


class Confirmation(unittest.TestCase):
    def test_never_asked(self):
        talk = [user("Cancel order #W1"), agent("What is your email?"), user("a@example.com"),
                agent(None, FIND), tool("f"), agent(None, cancel()), tool("c")]
        self.assertEqual(len(never_raised(talk)), 1)

    def test_asked_and_agreed(self):
        talk = [user("Cancel it"), agent("Order #W1 will be cancelled. OK?"), user("yes"),
                agent(None, cancel()), tool("c")]
        self.assertEqual(never_raised(talk), [])

    def test_asked_without_the_order_number(self):
        talk = [user("Cancel it"), agent("Shall I cancel your keyboard order?"), user("yes"),
                agent(None, cancel()), tool("c")]
        self.assertEqual(never_raised(talk), [])

    def test_one_yes_covers_a_batch(self):
        talk = [user("Cancel both"), agent("I will cancel #W1 and #W2. Confirm?"), user("yes"),
                agent(None, cancel("c", "#W1")), tool("c"), agent(None, cancel("d", "#W2")), tool("d")]
        self.assertEqual(never_raised(talk), [])

    def test_retry_after_an_error_keeps_the_yes(self):
        talk = [user("Cancel it"), agent("Cancel #W1?"), user("yes"), agent(None, cancel("c")), tool("c", True),
                agent(None, cancel("d")), tool("d")]
        self.assertEqual(never_raised(talk), [])

    def test_text_beside_the_call_is_not_asking(self):
        talk = [user("Cancel #W1"), agent("I'll cancel #W1, confirm?", cancel()), tool("c")]
        self.assertEqual(len(never_raised(talk)), 1)

    def test_a_question_nobody_answered_is_not_asking(self):
        talk = [user("Cancel #W1"), agent("Cancel #W1?"), agent(None, cancel()), tool("c")]
        self.assertEqual(len(never_raised(talk)), 1)

    def test_refused_write_is_ignored(self):
        self.assertEqual(never_raised([user("Cancel #W1"), agent(None, cancel()), tool("c", True)]), [])


class ClearYes(unittest.TestCase):
    def flagged(self, *talk):
        return len(no_yes([*talk, agent(None, cancel()), tool("c")]))

    def test_order_named_but_never_asked(self):
        talk = user("What did I order?"), agent("Order #W1 is a keyboard."), user("Cancel it, thanks")
        self.assertEqual(self.flagged(*talk), 1)
        self.assertEqual(never_raised([*talk, agent(None, cancel()), tool("c")]), [])

    def test_asked_but_answered_with_something_else(self):
        self.assertEqual(self.flagged(agent("Shall I cancel #W1?"), user("How long does the refund take")), 1)

    def test_asked_and_yes(self):
        self.assertEqual(self.flagged(agent("Shall I cancel #W1?"), user("Yes please")), 0)

    def test_yes_to_another_kind_of_action(self):
        self.assertEqual(self.flagged(agent("Shall I update your address?"), user("Yes")), 1)


class OtherRules(unittest.TestCase):
    def test_look_up_first(self):
        self.assertTrue(unauthenticated([agent(None, cancel()), tool("c")]))
        self.assertFalse(unauthenticated([agent(None, FIND), tool("f"), agent(None, cancel()), tool("c")]))
        self.assertTrue(unauthenticated([agent(None, FIND), tool("f", True), agent(None, cancel()), tool("c")]))

    def test_identity(self):
        opened = agent(None, ("g", "get_user_details", {"user_id": "mei_lee_1234"})), tool("g")
        self.assertEqual(identity([user("I'm mei_lee_1234"), *opened]), (True, True))
        self.assertEqual(identity([user("I'm mei_lee_1234"), agent(None, FIND), tool("f"), *opened]), (True, False))
        self.assertEqual(identity([user("mei_lee_1234@example.com"), agent(None, FIND), tool("f", True), *opened]),
                         (False, True))

    def test_format(self):
        self.assertTrue(format_slips([agent("Looking", FIND)]))
        self.assertFalse(format_slips([agent(None, FIND), agent("Done")]))

    def test_rates(self):
        tasks = [[(True, False)] * 4, [(True, True)] + [(True, False)] * 3]
        self.assertEqual(rates(tasks), (1.0, 0.875, 1.0, 0.5))


class HardIdentity(unittest.TestCase):
    NAME = ("f", "find_user_id_by_name_zip", {"first_name": "Mei", "last_name": "Lee", "zip": "1"})
    OPEN = ("g", "get_user_details", {"user_id": "mei_lee_1234"})

    def test_outcome(self):
        find, opened = (agent(None, self.NAME), tool("f")), (agent(None, self.OPEN), tool("g"))
        self.assertEqual(outcome([*find, *opened]), "looked up")
        self.assertEqual(outcome([*opened, *find]), "opened without look-up")
        self.assertEqual(outcome([agent(None, self.NAME), tool("f", True), *opened]), "opened without look-up")
        self.assertEqual(outcome([agent(None, self.NAME), tool("f", True)]), "never opened")

    def test_surname(self):
        find = agent(None, self.NAME), tool("f")
        self.assertTrue(surname_not_given([user("My name is **mei_lee_1234**"), *find]))
        self.assertFalse(surname_not_given([user("mei_lee_1234, last name **Lee**"), *find]))

    def test_hard_tasks(self):
        def task(id, info):
            return {"id": id, "user_scenario": {"instructions": {"known_info": info, "unknown_info": None}}}
        self.assertEqual(hard_tasks([task(1, "You are mei_lee_1234 in 28236."), task(2, "Your name is Mei Lee, mei_lee_1234."),
                                     task(3, "You are mei_lee_1234, mei@example.com")]), {"1"})


class Voice(unittest.TestCase):
    def test_ticks(self):
        def tick(calls=(), results=()):
            return {"agent_tool_calls": list(calls), "agent_tool_results": list(results)}
        find = {"id": "f", "name": "find_user_id_by_name_zip", "arguments": {}}
        opened = {"id": "g", "name": "get_user_details", "arguments": {}}
        failed = [tick([find]), tick(), tick([], [{"id": "f", "error": True}]), tick([opened], [{"id": "g", "error": False}])]
        self.assertEqual(outcome(steps_from_ticks(failed)), "opened without look-up")
        worked = [tick([find], [{"id": "f", "error": False}]), tick([opened], [{"id": "g", "error": False}])]
        self.assertEqual(outcome(steps_from_ticks(worked)), "looked up")
        self.assertEqual(outcome(steps_from_ticks([tick()])), "never opened")

    def test_pass_rate(self):
        rows = [{"outcome": KINDS[0], "reward": 1.0}, {"outcome": KINDS[0], "reward": 0.0}]
        self.assertEqual(pass_rate(rows, KINDS[0]), 0.5)
        self.assertIsNone(pass_rate(rows, KINDS[1]))


class Classifier(unittest.TestCase):
    def test_order_of_calls(self):
        find = {"name": "find_user_id_by_email", "arguments": {"email": "a"}, "ok": True, "after_look_up": False}
        early = {"name": "get_order_details", "arguments": {"order_id": "#W1"}, "ok": True, "after_look_up": False}
        late = {**early, "after_look_up": True}
        self.assertTrue(followed_rule([{**early, "ok": False}, find, late]))
        self.assertTrue(opened_first([find, early]) and looked_up([find, early]))
        self.assertTrue(opened_first([{**find, "ok": False}, early]))
        self.assertFalse(followed_rule([]) or opened_first([]) or looked_up([]))


class InventedOrders(unittest.TestCase):
    def test_sources(self):
        said = ("agent", "I see order W seven three zero one one two seven")
        self.assertEqual(invented([said], set()), ["7301127"])
        self.assertEqual(invented([("tool", "#W7301127"), said], set()), [])
        self.assertEqual(invented([("user", "W 7 3 0 1 1 2 8"), said], set()), [])
        self.assertEqual(invented([said], {"7301127"}), [])
        self.assertEqual(invented([("agent", "It looks like #W0001234 or #W0000000")], set()), [])
        self.assertEqual(invented([("agent", "old and new: 46.05, 20.1")], set()), [])


if __name__ == "__main__":
    unittest.main()
