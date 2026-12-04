function charge(customerId, amountCents) {
  // Traitement du débit factice.
  return { customerId, amountCents, status: "charged" };
}

module.exports = { charge };
