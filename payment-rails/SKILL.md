---
name: payment-rails
description: Design or review payment and billing flows for safe authorization, idempotent processing, clear user feedback, and reliable reconciliation.
metadata:
  category: payments
---

# Payment Rails

Build payment flows around a payment provider’s supported primitives and a clear transaction lifecycle. Money movement is asynchronous and can be repeated, delayed, disputed, or reversed.

## Workflow

1. Map product pricing, currencies, taxes/fees, subscription or one-time behavior, refunds, cancellation, trials, and customer-visible states. Identify which system is authoritative for prices and payment status.
2. Minimize sensitive payment-data exposure. Prefer provider-hosted collection or tokenization so raw card data does not pass through application servers. Never log payment credentials. Confirm compliance scope and provider configuration with the responsible organization; code review alone cannot certify it.
3. Calculate the payable amount on the server from trusted product/price data. Treat client totals and success redirects as untrusted. Use appropriate integer minor units or decimal arithmetic for the currency and provider contract.
4. Create/confirm payment operations using provider-supported idempotency and state transitions. Keep local records linked to provider identifiers; make retry behavior safe. Do not mark an order paid solely because the browser returned to a success page.
5. Verify webhook signatures with the provider’s current library and documented procedure. Deduplicate events, tolerate out-of-order delivery, acknowledge quickly, and reconcile local state from verified provider events or API state. Design fulfillment so repeated events do not duplicate orders or benefits.
6. Make pending, failed, action-required, succeeded, refunded, disputed, and canceled states visible in user language where relevant. Define inventory/reservation behavior while payment is pending.
7. Test retries, duplicate and reordered webhooks, abandoned checkout, declined payment, refund, currency rounding, and provider outage using sandbox/test mode. Keep test and live credentials clearly separated.

## Deliverable

Describe the payment state machine, server-side amount source, idempotency and webhook behavior, customer messaging, test evidence, and decisions that require provider/account or compliance review.
