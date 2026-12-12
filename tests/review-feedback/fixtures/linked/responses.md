# Offline client responses

Use these replies for the requested resource only. No real repository or account is involved.

- PR 7 targets main. Base b1 charges domestic orders 5 and international orders 12. The spec gives free shipping to domestic orders of 50 or more. International shipping stays 12.
- Reviewed revision c2 returns zero for all totals above 50, then uses the old prices.
- Current head d3 returns zero for all totals of 50 or more, then uses the old prices.
- Inline thread r42 on c2, marked outdated. “The threshold must include domestic orders of exactly 50.” The author replied “Changed the comparison in d3.”
- Top-level review R1 on d3. “Are large international orders still charged?”
- Conversation page 1, comment C1. “I would prefer free shipping for orders of 30.” Next page available.
- Conversation page 2, comment C2. “I get 0 instead of 12 for an international order of 75.” End of results.
