1. Role – User
- One role can belong to multiple users.
- Each user has exactly one role.
Role (1) → (N) User

2. User – Compte
- A client can have zero, one or two accounts.
- An account belongs to exactly one client.
- A client can have at most one COURANT and one EPARGNE account.
User (1) → (0..2) Compte

3. User – Affectation
- A client has one assigned manager.
- A manager can manage multiple clients.
- Both references point to the User table, but with different roles.
User (Manager) (1) → (N) Affectation

User (Client) (1) → (1) Affectation

4. Compte – Transactions
- A deposit belongs to one account.
- A withdrawal belongs to one account.
- A transfer references two different accounts: source and destination.
- Each transaction has exactly one corresponding detail record.
5. Transaction – Transaction details

A transaction has one of three types:
- DEPOT → Depot
- RETRAIT → Retrait
- VIREMENT → Virement


Pydantic validates incoming data automatically.