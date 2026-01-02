This is a social media application where people can signup and connect with each other. Following is the journey of an user.

- User registers in the signup page with basic details.
- User can login to the website.
- User can search for other users in the homepage.
- User will be able to view the searched users details with the status of their connection.

---

User should be able to send a connection request to other users from this search view itself. Once a connection request is sent, the other user will have an accept option for this user now. e.g. If u1 sends a connection request to u2, u2 won't have a send connection option anymore, u2 will see an Accept action while searched for u1 from it's session.

Here's how the connection actions should work. In the backend, the possible incoming action values are "ACCEPT" and "REQUEST_CONNECTION" (case-sensitive), if it's not either of these, a 400 should be returned saying invalid action type.

1. Sending a connection request
   - Once Request Connection button is clicked, a new ConnectionRequest should be created from the current session user (let's say u1) to the user it's sending a connection request to (let's say u2). Upon succes, in the frontend, the "Request Connection" button should change to "Requested" with a disabled button.
   - Some validations are to be performed before creating this ConnectionRequest object. In case of validation failure, an alert is to be shown in the frontend with the error message from backend.
     - If a ConnectionRequest already exists from u1 to u2, a 409 should be returned.
     - If a ConnectionRequest already exists from u2 to u1, a 400 should be returned saying already a connection request exists from other user, please refresh and accept the connection instead.
     - If u1 and u2 are already connected (in any way (user1=u1, user2=u2) or (user1=u2, user2=u1)), it should return a 400 saying they're already connected.
2. Accepting a connection request
   - Once u2 accepts the u1's connection request, a new Connection object will be created with these two users as user1 and user2. The order doesn't matter in a connection object, setting u1 as user1 and u2 as user2, or u1 as user2 and u2 as user1 both are valid.
   - Also, the existing ConnectionRequest object from u1 to u2 should be deleted.
   - In the frontend, the "Accept" button should change to "Connected" with a disabled button.
   - In this case, some validations are to be performed before making DB operations. In case of validation failure, an alert is to be shown in the frontend with the error message from backend.
     - If u1 and u2 are already connected (in any way (user1=u1, user2=u2) or (user1=u2, user2=u1)), it should return a 409 saying they're already connected.
     - If no ConnectionRequest object is present from u1 to u2, a 404 should be returned saying no such Connection request is present. Note that even in case when u2 has sent a request to u1, the backend should reject if somehow an accept request comes for u2 to u1 connection. It'll fall in this category itself.
