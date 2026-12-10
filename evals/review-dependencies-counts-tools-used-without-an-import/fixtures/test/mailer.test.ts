import { subjectFor } from "../src/mailer.js";

describe("subjectFor", () => {
  it("formats the total in euros", () => {
    expect(subjectFor({ customerEmail: "a@b.c", number: "F-12", totalCents: 1999 })).toBe("Invoice F-12: 19.99 EUR");
  });
});
