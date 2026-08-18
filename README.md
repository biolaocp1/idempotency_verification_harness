# Idempotency Verification Harness

High-volume verifier for the claim:

> Repeating the same logical write with the same idempotency key produces at most one committed business effect.

The authoritative oracle is **committed side effects**, not HTTP response equality.

## Patterns tested

- serial retry
- concurrent duplicate burst
- response loss after durable processing
- crash after side effect but before outcome persistence
- delayed retry using the historical request age
- mixed concurrency plus delayed retry

## Historical scale

The controlled runner streams **2,000,000 logical historical requests**. It does not load the corpus into memory.

For the real environment, replace `make_request()` with a streaming reader over the anonymized request archive while preserving the original idempotency key, canonical body/hash, endpoint, timestamp/age, and any resource identifier.

## Controlled defects

The included fake API deliberately contains three defects so the harness can prove it detects them:

1. idempotency records expire after 30 days
2. a crash after the business effect but before outcome persistence allows replay
3. a sparse non-atomic concurrent-claim race

These are synthetic fault signatures only.

## Production proof boundary

A zero-violation controlled run would only validate the harness. To claim the actual API is idempotent across the full historical volume:

1. replay the actual historical corpus against the actual test-service adapter
2. exercise all retry/concurrency/failure patterns
3. query the authoritative test DB/ledger/event sink for committed effects
4. verify every key maps to at most one effect and one logical resource
5. verify same-key/different-payload requests are rejected
6. retain deterministic failure examples for every violation

Do not send these tests to production or allow real external side effects.
