---
name: inbox-delivery
description: Design reliable transactional email delivery, including templates, queueing, suppression, security, and delivery event handling.
metadata:
  category: messaging
---

# Inbox Delivery

Make important product email arrive, render clearly, and send only when its trigger is valid. Treat email as a production integration with deliverability, privacy, and abuse concerns.

## Workflow

1. Inventory transactional messages, trigger and recipient rules, urgency, localization, sender identities, and provider setup. Keep transactional messages distinct from promotional mail and apply the organization’s policy to each.
2. Send through a maintained provider/library. Keep credentials in a secret store, use a verified sender domain, and configure current authentication records using provider and DNS documentation. Do not guess DNS values.
3. Use version-controlled templates with plain-text alternatives, semantic accessible structure, clear subject/preheader, responsive layout, and safe escaping of user-provided values. Include only data needed for the message.
4. Queue sends when they must survive request or provider failure. Use idempotent event keys so retries do not spam recipients; define expiration for time-sensitive messages. Keep one-time links unpredictable, scoped, and expiring, and avoid placing secrets in analytics-visible URLs.
5. Process provider webhooks safely: verify authenticity, deduplicate events, handle bounce/complaint/suppression and delivery delays, and prevent repeated sends to addresses that should be suppressed. Distinguish accepted by provider from delivered to a mailbox.
6. Preview and test in development/sandbox across representative mail clients. Verify links, locale/time-zone, dark mode behavior where practical, text-only fallback, and failure/retry paths. Monitor bounce, complaint, suppression, and provider error trends.

## Guardrails

Do not send real email to users during development or load testing without authorization. Rules for unsubscribe, consent, retention, and required content vary by message type and jurisdiction; confirm with the organization’s policy owner.

## Deliverable

Describe triggers, idempotency, templates, sender/authentication setup, event handling, test evidence, and unresolved provider or policy dependencies.
