function formatCurrency(amount) {
  return `₹${amount.toFixed(2)}`;
}

const buildInvoiceSummary = (invoice) => {
  const lines = [
    `Subtotal: ${formatCurrency(invoice.subtotal)}`,
    `Discount: -${formatCurrency(invoice.discount)}`,
    `Tax: ${formatCurrency(invoice.tax)}`,
    `Total: ${formatCurrency(invoice.total)}`,
  ];
  return lines.join("\n");
};

const printReport = (orderId, invoice) => {
  console.log(`Invoice for order ${orderId}`);
  console.log(buildInvoiceSummary(invoice));
  console.log(debugLogLevel);
};

module.exports = { formatCurrency, buildInvoiceSummary, printReport };
