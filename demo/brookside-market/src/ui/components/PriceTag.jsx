// Formatted price label.

export default function PriceTag() {
  return <div>PriceTag</div>;
}

function formatPrice(cents) { return '$' + (cents / 100).toFixed(2); }
