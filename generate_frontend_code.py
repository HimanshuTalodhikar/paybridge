import os

files = {
    "frontend/src/index.css": """@tailwind base;
@tailwind components;
@tailwind utilities;

@layer base {
  body {
    @apply bg-gray-50 text-gray-900;
  }
}
""",
    "frontend/src/App.jsx": """import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
import { Toaster } from 'react-hot-toast';
import RegisterMerchant from './pages/RegisterMerchant';
import Dashboard from './pages/Dashboard';
import PaymentSimulation from './pages/PaymentSimulation';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <nav className="bg-white shadow-sm border-b">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex justify-between h-16 items-center">
              <div className="flex-shrink-0 flex items-center">
                <span className="text-2xl font-bold text-indigo-600">PayBridge</span>
              </div>
              <div className="flex space-x-8">
                <Link to="/" className="text-gray-700 hover:text-indigo-600 font-medium">Dashboard</Link>
                <Link to="/register" className="text-gray-700 hover:text-indigo-600 font-medium">Register</Link>
                <Link to="/payment" className="text-gray-700 hover:text-indigo-600 font-medium">Payment Demo</Link>
              </div>
            </div>
          </div>
        </nav>
        <main className="max-w-7xl mx-auto py-6 sm:px-6 lg:px-8">
          <Routes>
            <Route path="/" element={<Dashboard />} />
            <Route path="/register" element={<RegisterMerchant />} />
            <Route path="/payment" element={<PaymentSimulation />} />
          </Routes>
        </main>
        <Toaster position="top-right" />
      </div>
    </Router>
  );
}

export default App;
""",
    "frontend/src/pages/RegisterMerchant.jsx": """import { useState } from 'react';
import axios from 'axios';
import toast from 'react-hot-toast';

export default function RegisterMerchant() {
  const [formData, setFormData] = useState({ businessName: '', email: '', password: '', callbackUrl: '' });
  const [apiKey, setApiKey] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post('http://localhost:8080/api/merchants/register', formData);
      setApiKey(res.data.apiKey);
      localStorage.setItem('PAYBRIDGE_API_KEY', res.data.apiKey);
      toast.success('Merchant registered successfully!');
    } catch (err) {
      toast.error('Registration failed');
    }
  };

  return (
    <div className="max-w-md mx-auto bg-white p-8 rounded-lg shadow-sm border mt-10">
      <h2 className="text-2xl font-bold mb-6 text-gray-800">Merchant Registration</h2>
      {apiKey ? (
        <div className="p-4 bg-green-50 border border-green-200 rounded-md">
          <p className="text-green-800 font-medium mb-2">Registration Successful!</p>
          <p className="text-sm text-gray-600 mb-1">Your API Key (Save it safely):</p>
          <code className="block p-2 bg-white rounded border text-indigo-600 font-mono text-sm break-all">{apiKey}</code>
        </div>
      ) : (
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700">Business Name</label>
            <input type="text" className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border focus:border-indigo-500 focus:ring-indigo-500" required
              onChange={e => setFormData({...formData, businessName: e.target.value})} />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700">Email</label>
            <input type="email" className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border focus:border-indigo-500 focus:ring-indigo-500" required
              onChange={e => setFormData({...formData, email: e.target.value})} />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700">Password</label>
            <input type="password" className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border focus:border-indigo-500 focus:ring-indigo-500" required
              onChange={e => setFormData({...formData, password: e.target.value})} />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700">Callback URL (Webhook)</label>
            <input type="url" className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border focus:border-indigo-500 focus:ring-indigo-500" required
              onChange={e => setFormData({...formData, callbackUrl: e.target.value})} />
          </div>
          <button type="submit" className="w-full flex justify-center py-2 px-4 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-indigo-600 hover:bg-indigo-700">
            Register
          </button>
        </form>
      )}
    </div>
  );
}
""",
    "frontend/src/pages/Dashboard.jsx": """import { useState, useEffect } from 'react';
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
""",
    "frontend/src/pages/PaymentSimulation.jsx": """import { useState } from 'react';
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
""",
    "frontend/tailwind.config.js": """/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}
"""
}

for path, content in files.items():
    full_path = os.path.join('/Users/himanshutalodhikar/Desktop/paybridge', path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w') as f:
        f.write(content)
    print(f"Wrote {full_path}")
