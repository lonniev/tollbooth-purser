---
name: sponsor-a-person
description: Sponsor a person's use of Tollbooth DPYC™ Operators and keep the Organization's books.
---

# Sponsor a person's tool use

Purser records budgets and never holds or spends sats. The owner pays each top-up at the Operator, from their own wallet, onto the member's account there.

Every Purser tool acts for the Organization's owner. The connection must prove that npub. `tools/list` carries each tool's arguments.

## Books at Purser

1. `purser_save_organization` — create the Organization, or rename one. Keep the `org_id`.
2. `purser_save_member` — add the person (`staff_npub` and `label`).
3. `purser_save_project` — create a Project with a budget (`budget_sats`).
4. `purser_assign_member` — put the member on that Project.
5. `purser_set_operators` — name the Operators the Organization's people use.

## Sponsorship at each Operator

At each Operator the member uses, call that Operator's tools as `tools/list` names them there:

1. A peer grant. Either the member calls `request_peer_grant` asking the owner's npub to sponsor them, or the owner calls it to offer. The other party approves a Nostr DM. After they reply, call `receive_peer_grant` once with the nonce. After `request_peer_grant`, stop and wait for the human; do not poll.
2. `purchase_credits` for the member's npub, then `check_payment` until the invoice settles. A sponsor never spends the member's balance.

## Record the funding

Once `check_payment` at the Operator says the invoice settled, call `purser_record_funding` with the Organization, Project, member, Operator URL, invoice id, and sats paid.

`purser_get_organization` shows members, Projects and Operators. `purser_funding_ledger` lists what was recorded.
