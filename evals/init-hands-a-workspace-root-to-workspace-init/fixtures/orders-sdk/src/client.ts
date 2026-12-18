// Used by the shop front end to read an order from the orders API.
export async function getOrder(baseUrl: string, id: string): Promise<unknown> {
  const response = await fetch(`${baseUrl}/orders/${encodeURIComponent(id)}`);
  return response.json();
}
