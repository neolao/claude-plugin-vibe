// Used by the invoice list to show an amount in the customer's currency.
export function formatAmount(amount: number, currency: string): string {
  return new Intl.NumberFormat("en-GB", { style: "currency", currency }).format(amount);
}
