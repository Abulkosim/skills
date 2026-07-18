# Transcript - Product & Platform Sync, July 15

Attendees: Priya (eng lead), Marcus (backend), Elena (product marketing), Tomas (mobile), Dana (VP product)

[00:02] Priya: OK, three topics today. Billing revamp launch, the mobile redesign timeline, and the database question Marcus raised.

[00:04] Marcus: Billing revamp is code-complete. Question is whether we launch to everyone Monday or gate it.

[00:06] Elena: Marketing wants a clean launch date, gating makes the announcement messy.

[00:07] Priya: I hear that, but if invoicing breaks we can't roll back a big-bang launch cleanly. We're shipping the billing revamp behind a feature flag. That's my call - rollback safety wins here.

[00:08] Elena: Fine, as long as we can still flip it fully on before the newsletter goes out.

[00:09] Priya: Marcus, can you draft the flag rollout plan - stages, percentages, kill criteria?

[00:10] Marcus: Yep, I'll have the rollout plan drafted by July 22.

[00:12] Dana: Next, mobile redesign. Design capacity is gone until September. I'm making the call: we postpone the mobile redesign to Q4.

[00:13] Tomas: For the record, I disagree. App store reviews keep flagging the old navigation, and waiting a quarter will hurt ratings.

[00:14] Dana: Noted, Tomas, and it's a fair concern, but we don't have designers to do it well before Q4. Decision stands.

[00:16] Marcus: Last thing - I still think we should look at moving off PostgreSQL to DynamoDB for the events table. The write volume projections are scary.

[00:17] Priya: That's a huge migration. I'm not comfortable deciding that in this meeting. Let's table the DynamoDB question - we need real cost numbers first.

[00:18] Marcus: OK, tabled.

[00:19] Elena: One more from me - pricing page copy still describes the old invoice layout. I'll update the pricing page copy. Can't commit to a date yet, depends on the flag schedule.

[00:20] Priya: Also, someone needs to file the SOC 2 evidence for the Q2 audit window. We didn't assign that last time either.

[00:21] Dana: Let's not leave without... ah, we're out of time. Follow up async on that one.

[00:21] Priya: Thanks all.
