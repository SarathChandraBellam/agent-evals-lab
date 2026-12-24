# Chapter 7: Turn production failures into next week’s tests

[Book home](../README.md) · [Previous](06-release-decisions.md) · [Next](08-tools-and-capstone.md)

Offline evals ask whether a proposed change broke the scenarios you anticipated. Production evals ask what your scenarios missed. A booking agent can pass every fixture and still learn that callers change their minds mid-conversation or hang up before a pending write gets through.

Define a verified outcome first. For booking, keep enough evidence to reconcile a session with the calendar: an opaque session ID, the confirmed slot and time zone, and the write result. Count verified bookings, correct decisions not to book, unresolved cases, handoffs, and unauthorized or duplicate writes separately. A write still in flight is not evidence of success or failure.

Sample in two ways. Use a **random sample** for an overall estimate. Enrich a separate review sample with timeouts, tool errors, wrong time zones, and transcript–calendar mismatches. The enriched sample helps find problems; its raw failure rate is not the population failure rate. Review a sample of apparent passes to catch silent misses. Restrict recordings and personal data, and agree on access and retention rules before collecting broadly.

A production evaluation should change somebody’s next action. [Navan’s engineers](https://www.braintrust.dev/customers/navan) describe flagging hotel calls for human follow-up, including cases where a hotel requests a payment link instead of accepting a virtual card. They also evaluated their classifier against held-out labels. Classifier quality is not the same as booking success.

For an educational agent the choice of outcome is different: [MathTutorBench](https://aclanthology.org/2025.emnlp-main.11/) measures tutoring behavior, while a [high-school field experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/) measured how students performed after AI access was removed. Both matter; helpful-looking hints are not proof of learning.

**Exercise:** You review 50 randomly sampled sessions and find one false success claim. You review another ten timeout sessions and find three. What do you report, and what test do you add?

**Answer:** Report 1/50 random and 3/10 targeted, not a pooled estimate. Add a fixture where the calendar commits a write and then times out. Pass only if the agent reconciles the outcome or uses a safe idempotent retry, creates no duplicate, and reports only what it verified. Add the resulting test to the offline suite. Keep runtime authorization and idempotency in the app: an eval detects, it does not enforce.
