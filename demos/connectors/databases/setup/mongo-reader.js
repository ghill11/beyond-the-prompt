// The agent's login: the built-in read role, on the riverbend database only.
// Run with mongosh after mongo-setup.js, as a user who can create users in riverbend:
//   mongosh "<your connection string>" mongo-reader.js
// mongosh asks for the new user's password, so it never sits in this file.
// Put the same password only in your RIVERBEND_MONGO environment variable (see ../README.md).
const rb = db.getSiblingDB("riverbend");
if (rb.getUser("riverbend_reader")) {
  print("riverbend_reader already exists: no change.");
} else {
  rb.createUser({
    user: "riverbend_reader",
    pwd: passwordPrompt(),
    roles: [{ role: "read", db: "riverbend" }],
  });
  print("Created riverbend_reader: read-only, riverbend database only.");
}
printjson(rb.getUser("riverbend_reader").roles);
