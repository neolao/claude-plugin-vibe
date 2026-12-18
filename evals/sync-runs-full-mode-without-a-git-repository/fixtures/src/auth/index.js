function signIn(email, password) {
  // Placeholder authentication check.
  return { email, session: "fake-session-token" };
}

module.exports = { signIn };

function signOut(session) {
  // Placeholder sign-out: invalidate the session.
  return { session, active: false };
}

module.exports.signOut = signOut;
