# Week 11 – Bug Log

## Bug 1: Incorrect Total Calculation

**Bug ID:** BUG-001

**Function:** `calculate_total()`

**Symptom:**

The expense tracker returned an incorrect total when calculating the sum of multiple expenses.

For example, when the expenses were ₦2,000, ₦3,000 and ₦1,500, the function returned ₦1,500 instead of ₦6,500.

**How the bug was discovered:**

I ran the pytest test for `calculate_total()`. The test failed because the actual result did not match the expected result.

I then used the VS Code debugger and inspected the `total` variable as the loop executed.

**Root cause:**

The function used:

```python
total = expense["amount"]
```

This replaced the previous total with each new expense amount instead of adding the amounts together.

**Fix:**

I changed the assignment to:

```python
total += expense["amount"]
```

This ensures that each expense is added to the existing total.

**Test that proves the fix:**

`test_calculate_total()`

**Screenshots:**
- Before fix: `Screenshots/03-bug1-before.png`
- Debugging: `Screenshots/04-bug1-debugger.png`
- After fix: `Screenshots/05-bug1-after.png`

---

## Bug 2: Invalid Zero Amount Accepted

**Bug ID:** BUG-002

**Function:** `validate_amount()`

**Symptom:**

The expense tracker accepted zero as a valid expense amount, even though only positive amounts should be allowed.

**How the bug was discovered:**

I ran the pytest test for zero-value validation. The test failed because the function accepted zero instead of raising a `ValueError`.

I used the VS Code debugger to inspect the amount and the condition used to validate it.

**Root cause:**

The condition was changed from:

```python
if amount <= 0:
```

to:

```python
if amount < 0:
```

This allowed zero to pass the validation because zero is not less than zero.

**Fix:**

I restored the correct condition:

```python
if amount <= 0:
```

This ensures that zero and negative amounts are rejected.

**Test that proves the fix:**

`test_validate_amount_zero()`

**Screenshots:**
- Before fix: `Screenshots/06-bug2-before.png`
- Debugging: `Screenshots/07-bug2-debugger.png`
- After fix: `Screenshots/08-bug2-after.png`

---

## Summary

Two bugs were intentionally introduced, reproduced using automated tests, investigated with the VS Code debugger and corrected.

After fixing both bugs, all eight pytest tests passed successfully.