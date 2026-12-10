import nodemailer from "nodemailer";

export interface Invoice {
  customerEmail: string;
  number: string;
  totalCents: number;
}

const transport = nodemailer.createTransport({ host: process.env.SMTP_HOST, port: 587 });

export function subjectFor(invoice: Invoice): string {
  return `Invoice ${invoice.number}: ${(invoice.totalCents / 100).toFixed(2)} EUR`;
}

export async function sendInvoice(invoice: Invoice): Promise<void> {
  await transport.sendMail({ to: invoice.customerEmail, subject: subjectFor(invoice), text: subjectFor(invoice) });
}
