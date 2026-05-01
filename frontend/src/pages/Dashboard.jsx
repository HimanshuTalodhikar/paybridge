import { useState, useEffect } from 'react';
import axios from 'axios';
import toast from 'react-hot-toast';

export default function Dashboard() {
  const [amount, setAmount] = useState('');
  const [currency, setCurrency] = useState('INR');
  const [order, setOrder] = useState(null);
  const apiKey = localStorage.getItem('PAYBRIDGE_API_KEY');

  if (!apiKey) {
    return <div className="text-center mt-20 text-gray-500">Please register or set API key in local storage.</div>;
  }

  const handleCreateOrder = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post('http://localhost:8080/api/orders/create', {
        amount: parseInt(amount),
        currency,
        receipt: 'receipt_' + Date.now()
      }, {
        headers: { 'X-API-KEY': apiKey }
      });
      setOrder(res.data);
      toast.success('Order Created!');
    } catch (err) {
      toast.error('Failed to create order');
    }
  };

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-8 mt-10">
      <div className="bg-white p-6 rounded-lg shadow-sm border">
        <h3 className="text-xl font-bold mb-4 text-gray-800">Create Order</h3>
        <form onSubmit={handleCreateOrder} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700">Amount (in smallest unit)</label>
            <input type="number" className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border" required
              value={amount} onChange={e => setAmount(e.target.value)} />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700">Currency</label>
            <select className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border" value={currency} onChange={e => setCurrency(e.target.value)}>
              <option value="INR">INR</option>
              <option value="USD">USD</option>
            </select>
          </div>
          <button type="submit" className="w-full bg-indigo-600 text-white p-2 rounded hover:bg-indigo-700">
            Create Order
          </button>
        </form>
      </div>

      <div className="bg-white p-6 rounded-lg shadow-sm border">
        <h3 className="text-xl font-bold mb-4 text-gray-800">Recent Order</h3>
        {order ? (
          <div className="space-y-2">
            <p><span className="font-semibold">Order ID:</span> <code className="bg-gray-100 p-1 rounded">{order.id}</code></p>
            <p><span className="font-semibold">Amount:</span> {order.amount} {order.currency}</p>
            <p><span className="font-semibold">Status:</span> <span className="text-blue-600 font-bold">{order.status}</span></p>
            <p><span className="font-semibold">Receipt:</span> {order.receipt}</p>
          </div>
        ) : (
          <p className="text-gray-500">No orders created yet.</p>
        )}
      </div>
    </div>
  );
}
