## What to tell a person about Purser

Purser is for an organization that pays for its people's use of Tollbooth DPYC services: a farm team, a studio, a family, a class.
The owner sponsors each member's top-ups, keeps the books in one place, and never holds anyone's keys.

What an owner gets:

- **One Organization, its members, and its Projects.** Members are the people it sponsors; each Project has a budget and the members working on it.
- **The services its people use.** The owner names the Operators the Organization's people use.
- **Sponsorship that stays where it belongs.** At each service, the owner can read a member's balance and statement and pay their top-ups. They never spend a member's balance.
- **A funding ledger.** Every top-up the Organization paid, booked to a member and a Project.
- **No account.** The owner and every member sign in with a Nostr key, and every payment is Bitcoin Lightning.

A good one-line pitch: *"Pay for your team's AI tools in one place, and see where every sat went."*

## For agents

Sponsorship lives at each Operator: a member asks the owner's npub to sponsor them there, or the owner offers, and the other approves by Nostr DM.
Purser's own tools keep the Organization's books; `tools/list` carries their arguments.
Every tool acts for the owner and needs the connection to prove that npub.
The composition skill is served as a `skill://` resource and as the `sponsor_a_person` prompt.
