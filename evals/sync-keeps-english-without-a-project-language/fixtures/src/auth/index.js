function signIn(email, password) {
  // Vérification d'authentification factice.
  return { email, session: "fake-session-token" };
}

module.exports = { signIn };
