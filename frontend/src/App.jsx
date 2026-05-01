import { BrowserRouter as Router, Routes, Route, Link } from 'react-router-dom';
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
