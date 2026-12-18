# AI-Generated Code Review Checklist

Before accepting generated code, check:

- [ ] I can explain what the code does.
- [ ] I ran it locally.
- [ ] I tested normal, empty, invalid, and unexpected inputs.
- [ ] User input is validated on the server.
- [ ] SQL uses parameters rather than string concatenation.
- [ ] Errors do not reveal secrets or internal details.
- [ ] Secrets and passwords are not committed to Git.
- [ ] HTTP handling, business rules, and data access are reasonably separated.
- [ ] Tests pass after changes.
- [ ] I understand the trade-offs of the suggested design.

## Review questions to ask AI

1. What assumptions does this code make?
2. What happens if input is missing or malformed?
3. Can untrusted input change a database query?
4. What happens if the database is unavailable?
5. Which tests would catch the most likely bugs?
6. Is this design more complex than the requirements need?
