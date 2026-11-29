---
name: notification-craft
description: Design useful in-product, push, or email notifications with clear triggers, user controls, accessibility, delivery behavior, and deduplication.
metadata:
  category: product-experience
---

# Notification Craft

Notify people when the information is timely and useful. A notification should earn attention, provide context, and lead to a meaningful next step without becoming noise.

## Workflow

1. Identify the user need, urgency, channel, trigger, recipient, and action. If the information can wait until the next visit, consider an in-product inbox instead of an interruptive channel.
2. Define preferences and quiet behavior. Separate essential service/security messages from optional updates according to product policy. Make opt-in/out, frequency, and category controls understandable.
3. Make delivery idempotent. Define a stable event key, deduplication window, ordering expectations, retry policy, expiration, and behavior when a user changes preferences after an event is queued.
4. Keep message content concise, specific, and safe on lock screens or shared devices. Avoid revealing sensitive details by default. Use a clear title, reason, and next action.
5. Deep-link to a relevant destination with appropriate authentication and authorization checks. Do not treat a notification link as proof of identity.
6. Support localization, accessible labels, platform permission states, and fallback behavior. Do not repeatedly prompt after a denial.
7. Measure meaningful outcomes and complaint/disable rates without collecting unnecessary personal content. Test duplicates, delayed delivery, preference changes, revoked permissions, and expired targets.

## Deliverable

Describe trigger rules, channel and preference model, deduplication, privacy, fallback behavior, copy, and test evidence. Distinguish provider acceptance from actual delivery or reading.
