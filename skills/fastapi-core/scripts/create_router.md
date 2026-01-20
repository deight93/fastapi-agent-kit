## create_router

Purpose:
Create a router module for a domain.

Inputs:
- domain_name
- base_path

Behavior:
- Create app/routers/{domain_name}.py
- Apply router template

Constraints:
- Router contains no business logic
- Use APIRouter and Depends
