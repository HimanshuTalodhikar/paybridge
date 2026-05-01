import { useState } from 'react';
import axios from 'axios';
import toast from 'react-hot-toast';

export default function PaymentSimulation() {
  const [orderId, setOrderId] = useState('');
  const [method, setMethod] = useState('UPI');
  const [result, setResult] = useState(null);

  const handlePay = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post('http://localhost:8080/api/payments/pay', {
        orderId,
        paymentMethod: method
      });
      setResult(res.data);
      if(res.data.status === 'SUCCESS') toast.success('Payment Successful!');
      else toast.error('Payment Failed');
    } catch (err) {
      toast.error('Payment Error');
    }
  };

  return (
    <div className="max-w-md mx-auto bg-white p-8 rounded-lg shadow-sm border mt-10">
      <h2 className="text-2xl font-bold mb-6 text-gray-800">Simulate Payment</h2>
      <form onSubmit={handlePay} className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700">Order ID</label>
          <input type="text" className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border focus:border-indigo-500 focus:ring-indigo-500" required
            value={orderId} onChange={e => setOrderId(e.target.value)} placeholder="Paste Order ID here" />
        </div>
        <div>
          <label className="block text-sm font-medium text-gray-700">Payment Method</label>
          <select className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border" value={method} onChange={e => setMethod(e.target.value)}>
            <option value="UPI">UPI</option>
            <option value="CARD">Credit/Debit Card</option>
            <option value="NETBANKING">Net Banking</option>
          </select>
        </div>
        <button type="submit" className="w-full flex justify-center py-2 px-4 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-green-600 hover:bg-green-700">
          Pay Now
        </button>
      </form>

      {result && (
        <div className={`mt-6 p-4 rounded-md ${result.status === 'SUCCESS' ? 'bg-green-50 border border-green-200' : 'bg-red-50 border border-red-200'}`}>
          <h4 className={`font-bold ${result.status === 'SUCCESS' ? 'text-green-800' : 'text-red-800'}`}>
            Payment {result.status}
          </h4>
          <p className="text-sm mt-1">Order: {result.orderId}</p>
        </div>
      )}
    </div>
  );
}
